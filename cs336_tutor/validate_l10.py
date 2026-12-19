#!/usr/bin/env python3
"""Comprehensive static + trace + factual + headless Chrome MathJax QA validator for CS336 Lecture 10 (site_l10/)."""

from __future__ import annotations

import argparse
import difflib
import functools
import http.server
import json
import re
import socketserver
import subprocess
import sys
import threading
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path("/Users/leopoldfitz/Documents/GitHub/lectures")
SITE_ROOT = REPO_ROOT / "cs336_tutor" / "site_l10"
TRACE_PATH = REPO_ROOT / "var" / "traces" / "lecture_10.json"
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

MODULE_FILES = [f"module_{i:02d}.html" for i in range(1, 11)]
ALL_HTML = ["index.html"] + MODULE_FILES
REQUIRED_ASSETS = ["style.css", "math.js", "vendor/tex-svg.js"]

REQUIRED_IMAGES = [
    "images/inference-schema.png",
    "images/gqa-speed.png",
    "images/gqa-accuracy.png",
    "images/mla-schema.png",
    "images/mla-accuracy.png",
    "images/mla-accuracy2.png",
    "images/cla-diagram.png",
    "images/cla-results.png",
    "images/longformer-attention.png",
    "images/deepseek-v4-attention.png",
    "images/awq-schema.png",
    "images/pruning-kd-loop.png",
    "images/pruning-kd.png",
    "images/speculative-sampling-algorithm.png",
    "images/speculative-sampling-results.png",
    "images/speculative-sampling-stats.png",
    "images/medusa-eagle.png",
    "images/paged-attention-fragmentation.png",
    "images/paged-attention-blocks.png",
    "images/paged-attention-logical.png",
    "images/paged-attention-sharing.png",
    "images/paged-attention-parallel.png",
]

OWNER_MAP = {
    "index.html": "l10-scaffold",
    "style.css": "l10-scaffold",
    "math.js": "l10-scaffold",
    "vendor/tex-svg.js": "l10-scaffold",
    "module_01.html": "l10-p1",
    "module_02.html": "l10-p1",
    "module_03.html": "l10-p1",
    "module_04.html": "l10-p2",
    "module_05.html": "l10-p2",
    "module_06.html": "l10-p2",
    "module_07.html": "l10-p3",
    "module_08.html": "l10-p3",
    "module_09.html": "l10-p4",
    "module_10.html": "l10-p4",
}

EXPECTED_NAV = {
    "module_01.html": ["index.html", "module_02.html"],
    "module_02.html": ["module_01.html", "module_03.html"],
    "module_03.html": ["module_02.html", "module_04.html"],
    "module_04.html": ["module_03.html", "module_05.html"],
    "module_05.html": ["module_04.html", "module_06.html"],
    "module_06.html": ["module_05.html", "module_07.html"],
    "module_07.html": ["module_06.html", "module_08.html"],
    "module_08.html": ["module_07.html", "module_09.html"],
    "module_09.html": ["module_08.html", "module_10.html"],
    "module_10.html": ["module_09.html", "index.html"],
}

# Exact 1-indexed step ranges in var/traces/lecture_10.json (437 steps total)
EXPECTED_TRACE_RANGES: dict[str, tuple[int, int]] = {
    "module_01.html": (1, 52),      # main intro + landscape + review_transformer
    "module_02.html": (51, 168),    # review_of_arithmetic_intensity + arithmetic_intensity_of_inference
    "module_03.html": (167, 224),   # throughput_and_latency + llama2_13b_config + compute_transformer_performance_stats
    "module_04.html": (222, 261),   # main lossy intro + reduce_kv_cache_size (GQA + MLA)
    "module_05.html": (262, 286),   # reduce_kv_cache_size (CLA + Local + DeepSeek v4 + Summary)
    "module_06.html": (285, 320),   # quantization
    "module_07.html": (319, 342),   # model_pruning + From scratch/Distillation recipes
    "module_08.html": (341, 379),   # speculative_sampling
    "module_09.html": (380, 405),   # main dynamic workloads + continuous_batching
    "module_10.html": (404, 437),   # paged_attention + main Summary
}

# Required local images per module
MODULE_REQUIRED_IMAGES: dict[str, list[str]] = {
    "module_01.html": ["images/inference-schema.png"],
    "module_04.html": [
        "images/gqa-speed.png",
        "images/gqa-accuracy.png",
        "images/mla-schema.png",
        "images/mla-accuracy.png",
        "images/mla-accuracy2.png",
    ],
    "module_05.html": [
        "images/cla-diagram.png",
        "images/cla-results.png",
        "images/longformer-attention.png",
        "images/deepseek-v4-attention.png",
    ],
    "module_06.html": ["images/awq-schema.png"],
    "module_07.html": ["images/pruning-kd-loop.png", "images/pruning-kd.png"],
    "module_08.html": [
        "images/speculative-sampling-algorithm.png",
        "images/speculative-sampling-results.png",
        "images/speculative-sampling-stats.png",
        "images/medusa-eagle.png",
    ],
    "module_10.html": [
        "images/paged-attention-fragmentation.png",
        "images/paged-attention-blocks.png",
        "images/paged-attention-logical.png",
        "images/paged-attention-sharing.png",
        "images/paged-attention-parallel.png",
    ],
}

# Ground-truth factual anchor checks: list of (description, regex_pattern) that MUST appear in each module
MODULE_FACT_CHECKS: dict[str, list[tuple[str, str]]] = {
    "module_01.html": [
        ("OpenAI 8.6T tokens/day", r"8\.6\s*T"),
        ("DeepSeek v4 32T training tokens", r"32\s*T"),
        ("vLLM engine", r"vLLM"),
        ("SGLang engine", r"SGLang"),
        ("TensorRT-LLM engine", r"TensorRT-LLM"),
        ("llama.cpp engine", r"llama\.cpp"),
        ("TTFT metric", r"TTFT"),
    ],
    "module_02.html": [
        ("H100 989 TFLOP/s", r"989"),
        ("H100 3.35 TB/s", r"3\.35"),
        ("H100 accelerator intensity ~295", r"295"),
        ("Naive inference O(T^3)", r"T\^3|T³"),
        ("SwiGLU MLP 6BTDF FLOPs", r"6\s*B\s*T\s*D\s*F|6BTDF"),
        ("FlashAttention 4BSTD FLOPs", r"4\s*B\s*S\s*T\s*D|4BSTD"),
    ],
    "module_03.html": [
        ("Llama 2 13B exact params (~13.02B / 13,015,449,600)", r"13(?:,|\{,\})?015(?:,|\{,\})?449(?:,|\{,\})?600|13\.015|13\.02"),
        ("b1 memory (~26.87 GB / 26,869,760,000)", r"26\.87|26\.9\s*(?:\\GB|GB)|26(?:,|\{,\})?869(?:,|\{,\})?760(?:,|\{,\})?000"),
        ("b1 latency (~8.02 ms)", r"8\.02|0\.00802"),
        ("b1 throughput (~124.7 tok/s)", r"124\.68|124\.7|124\.67"),
        ("b64 memory (~79.72 GB / 79,717,990,400)", r"79\.72|79\.7\s*(?:\\GB|GB)|79(?:,|\{,\})?717(?:,|\{,\})?990(?:,|\{,\})?400"),
        ("b64 latency (~23.80 ms)", r"23\.80|23\.8\s*(?:\\ms|ms)|0\.0238"),
        ("b64 throughput (~2689 tok/s)", r"2(?:,|\{,\})?689"),
        ("b256 memory (~240.78 GB / 240,779,264,000)", r"240\.78|240\.8\s*(?:\\GB|GB)|240(?:,|\{,\})?779(?:,|\{,\})?264(?:,|\{,\})?000"),
        ("b256 latency (~71.87 ms)", r"71\.87|71\.9\s*(?:\\ms|ms)|0\.0719|0\.07187"),
        ("b256 throughput (~3562 tok/s)", r"3(?:,|\{,\})?562|3(?:,|\{,\})?561"),
    ],
    "module_04.html": [
        ("k8_b64 params (~11.34B / 11,337,728,000)", r"11(?:,|\{,\})?337(?:,|\{,\})?728(?:,|\{,\})?000|11\.34|11\.338|11\.3377"),
        ("k8_b64 memory (~33.41 GB / 33,412,874,240)", r"33\.41|33\.4\s*(?:\\GB|GB)|33(?:,|\{,\})?412(?:,|\{,\})?874(?:,|\{,\})?240"),
        ("k8_b64 latency (~9.97 ms)", r"9\.97|0\.00997"),
        ("k8_b64 throughput (~6417 tok/s)", r"6(?:,|\{,\})?417|6(?:,|\{,\})?416"),
        ("k8_b256 memory (~65.63 GB / 65,625,128,960)", r"65\.63|65\.6\s*(?:\\GB|GB)|65(?:,|\{,\})?625(?:,|\{,\})?128(?:,|\{,\})?960"),
        ("k8_b256 latency (~19.59 ms)", r"19\.59|19\.6\s*(?:\\ms|ms)|0\.0196|0\.01959"),
        ("k8_b256 throughput (~13068 tok/s)", r"13(?:,|\{,\})?068"),
        ("MLA 16384 -> 512", r"16(?:,|\{,\})?384"),
        ("MLA compressed dim 512", r"\b512\b"),
        ("MLA decoupled RoPE 64 -> 576", r"\b576\b"),
    ],
    "module_05.html": [
        ("Cross-Layer Attention (CLA)", r"CLA|Cross-Layer"),
        ("Sliding window / Local attention", r"滑动窗口|Sliding|Longformer|Mistral"),
        ("DeepSeek v4 1M context", r"1\s*M|100\s*万"),
        ("CSA / DSA / HCA", r"CSA[\s\S]*DSA[\s\S]*HCA|HCA[\s\S]*DSA|CSA"),
    ],
    "module_06.html": [
        ("Affine quant x=5.2342", r"5\.2342"),
        ("Affine quant x_quant=56", r"\b56\b"),
        ("Affine dequant x_approx=5.2", r"\b5\.2\b"),
        ("FP8 E4M3 [-240, 240]", r"240"),
        ("INT8 [-128, 127]", r"128.*127|127"),
        ("GPTQ Hessian", r"GPTQ"),
        ("AWQ 4x memory & 3.2x speedup", r"3\.2\s*(?:\\times|[x×倍])"),
    ],
    "module_07.html": [
        ("Minitron paper", r"Minitron|2407\.14679"),
        ("1024 calibration samples", r"1(?:,|\{,\})?024"),
        ("From-scratch vs Distillation recipe", r"蒸馏|Distillation"),
    ],
    "module_08.html": [
        ("Speculative {A, B} example", r"q\(A\)|q\(B\)"),
        ("Residual max(q - p, 0)", r"\\max|max\s*\("),
        ("70B/8B or 8B/1B pairing", r"70\s*B"),
        ("Medusa", r"Medusa"),
        ("EAGLE", r"EAGLE"),
    ],
    "module_09.html": [
        ("Orca OSDI 2022", r"Orca"),
        ("Selective batching [3+9+5, H] = [17, H]", r"3\s*\+\s*9\s*\+\s*5|\b17\b"),
        ("Iteration-level scheduling", r"迭代级|Iteration-Level|iteration-level"),
        ("Chunked Prefill / Disaggregation", r"Chunked|Sarathi|DistServe|分离"),
    ],
    "module_10.html": [
        ("PagedAttention / vLLM SOSP 2023", r"PagedAttention"),
        ("Copy-on-Write (CoW)", r"Copy-on-Write|CoW|写时复制"),
        ("FlashDecoding", r"FlashDecoding|Flash-Decoding"),
        ("CUDA Graphs", r"CUDA\s*[Gg]raph"),
        ("RadixAttention", r"RadixAttention"),
    ],
}

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

FORBIDDEN_MATHJAX_CMDS = re.compile(
    r"\\(?:cancelto|cancel|bcancel|xcancel|enclose|bbox|require|color|textcolor|colorbox|fcolorbox|definecolor)\b"
)

L10_MACROS = (
    r"TTFT|TPOT|AI|KV|MHA|GQA|MQA|MLA|CLA|CSA|DSA|HCA|QAT|PTQ|GPTQ|AWQ|"
    r"FLOPs|BW|GB|TB|MB|MiB|ms|us|softmax|clip|mean|std|tr|KL|Swish|GELU|"
    r"ReLU|RMSNorm|LN|FFN|MLP|Attn|Attention|MFU|Var|MSE|sigmoid|CE"
)

SVG_LATEX_PATTERNS = re.compile(
    r"(\\\(|\\\)|\\\[|\\\]|\$\$|"
    r"\\(?:times|frac|sum|prod|sqrt|cdot|leq|geq|neq|approx|infty|text|mathrm|mathbf|"
    r"operatorname|mathbb|alpha|beta|gamma|delta|sigma|theta|lambda|mu|pi|"
    rf"rightarrow|leftarrow|to|{L10_MACROS})\b)"
)

UNRENDERED_TEX_PATTERN = re.compile(
    r"(\\\(|\\\)|\\\[|\\\]|\$\$|"
    r"\\(?:frac|sum|prod|sqrt|operatorname|mathbb|mathrm|mathbf|times|approx|leq|geq|infty|cdot|"
    rf"{L10_MACROS})\b)"
)

# Catch stray $...$ LaTeX delimiters (excluding currency like $100, $10M, $5B)
STRAY_DOLLAR_TEX = re.compile(
    r"(?<!\$)\$(?!\$)([^$\n]{1,80}(?:\\[A-Za-z]+|[_^{}])[^$\n]{0,80})(?<!\$)\$(?!\$)"
)
STRAY_SIMPLE_DOLLAR_VAR = re.compile(
    r"(?<!\$)\$(?!\$)([A-Za-z][A-Za-z0-9]?(?:\s*[=<>+\-*/]\s*[A-Za-z0-9/]+)?)(?<!\$)\$(?!\$)"
)


def owner_tag(name: str) -> str:
    return f"[{OWNER_MAP.get(name, 'unknown')}]"


def offset_to_line(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def mask_blocks(text: str, tags: tuple[str, ...]) -> str:
    """Replace matched HTML tag blocks with same-line-count spaces so line numbers are preserved."""
    pat = re.compile(r"<(" + "|".join(tags) + r")\b[\s\S]*?</\1>", re.IGNORECASE)

    def _repl(m: re.Match[str]) -> str:
        return re.sub(r"[^\n]", " ", m.group(0))

    return pat.sub(_repl, text)


def load_trace() -> list[dict]:
    if not TRACE_PATH.exists():
        return []
    data = json.loads(TRACE_PATH.read_text(encoding="utf-8"))
    return data.get("steps", [])


def extract_normalized_sidebar(text: str) -> str | None:
    """Extract <aside class="sidebar">...</aside> with class="active" removed for byte-identical checks."""
    m = re.search(r'<aside\s+class="sidebar"[^>]*>[\s\S]*?</aside>', text)
    if not m:
        return None
    raw = m.group(0)
    norm = re.sub(r'\s+class="active"', "", raw)
    norm = re.sub(
        r'class="([^"]*\bactive\b[^"]*)"',
        lambda cm: (
            f'class="{" ".join(c for c in cm.group(1).split() if c != "active")}"'
            if [c for c in cm.group(1).split() if c != "active"]
            else ""
        ),
        norm,
    )
    norm = re.sub(r"\s+>", ">", norm)
    return norm.strip()


class TagBalanceChecker(HTMLParser):
    """Checks HTML tag nesting/matching outside <script>, <style>, and <svg>."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.stack: list[tuple[str, int]] = []
        self.errors: list[str] = []
        self.skip_depth = 0
        self.skip_tag: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth += 1
            return
        if tag in ("script", "style", "svg"):
            self.skip_tag = tag
            self.skip_depth = 1
            return
        if tag in VOID_TAGS:
            return
        line, _ = self.getpos()
        self.stack.append((tag, line))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        return

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth -= 1
                if self.skip_depth == 0:
                    self.skip_tag = None
            return
        if tag in VOID_TAGS:
            return
        line, _ = self.getpos()
        if not self.stack:
            self.errors.append(f"line {line}: unexpected closing </{tag}>")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            for idx in range(len(self.stack) - 1, -1, -1):
                if self.stack[idx][0] == tag:
                    unclosed = self.stack[idx + 1 :]
                    self.errors.append(
                        f"line {line}: </{tag}> closed while {unclosed} still open"
                    )
                    del self.stack[idx:]
                    return
            self.errors.append(
                f"line {line}: mismatched </{tag}> (top of stack is <{self.stack[-1][0]}> from line {self.stack[-1][1]})"
            )

    def finish(self) -> list[str]:
        if self.skip_tag:
            self.errors.append(f"unclosed <{self.skip_tag}> block")
        for tag, line in self.stack:
            self.errors.append(f"line {line}: unclosed <{tag}>")
        return self.errors


class QuizDetailsCounter(HTMLParser):
    """Count <details> inside .quiz containers (with fallback to total <details>)."""

    def __init__(self) -> None:
        super().__init__()
        self.quiz_div_depths: list[int] = []
        self.div_depth = 0
        self.has_quiz_div = False
        self.quiz_details = 0
        self.total_details = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in ("div", "section"):
            self.div_depth += 1
            cls = dict(attrs).get("class") or ""
            if re.search(r"\bquiz\b", cls):
                self.has_quiz_div = True
                self.quiz_div_depths.append(self.div_depth)
        elif t == "details":
            self.total_details += 1
            if self.quiz_div_depths:
                self.quiz_details += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in ("div", "section"):
            if self.quiz_div_depths and self.quiz_div_depths[-1] == self.div_depth:
                self.quiz_div_depths.pop()
            self.div_depth = max(0, self.div_depth - 1)


def count_quizzes(html_fragment: str) -> tuple[int, int]:
    parser = QuizDetailsCounter()
    parser.feed(html_fragment)
    if parser.has_quiz_div and parser.quiz_details > 0:
        return parser.quiz_details, parser.total_details
    return parser.total_details, parser.total_details


def mathjs_allows_single_dollar(root: Path) -> bool:
    math_js = root / "math.js"
    if not math_js.exists():
        return False
    txt = math_js.read_text(encoding="utf-8")
    m = re.search(r"inlineMath\s*:\s*\[([^\]]+)\]", txt)
    if not m:
        return False
    return "'$'" in m.group(1) or '"$"' in m.group(1)


def check_style_css(root: Path, errors: list[str], warnings: list[str]) -> None:
    css_path = root / "style.css"
    if not css_path.exists():
        return
    css = css_path.read_text(encoding="utf-8")
    # Guard against the L9 descendant `.diagram-box svg` bug that breaks MathJax <svg> inside .diagram-cap
    if re.search(r"\.diagram-box\s+svg\b", css):
        errors.append(
            "[l10-scaffold] style.css: uses descendant selector `.diagram-box svg` instead of direct-child `.diagram-box > svg` (breaks inline MathJax SVGs in .diagram-cap)"
        )


class QuietTrackingHandler(http.server.SimpleHTTPRequestHandler):
    """Static file handler that records 4xx/5xx responses per request."""

    http_errors: list[tuple[str, int]] = []

    def log_message(self, format: str, *args) -> None:
        return

    def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
        if self.path != "/favicon.ico":
            self.__class__.http_errors.append((self.path, code))
        super().send_error(code, message, explain)


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def start_local_server(root: Path) -> tuple[ThreadingHTTPServer, int]:
    QuietTrackingHandler.http_errors = []
    handler = functools.partial(QuietTrackingHandler, directory=str(root))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def filter_chrome_console_errors(stderr_text: str) -> list[str]:
    """Extract real JS/network console errors from Chrome stderr while ignoring macOS headless noise."""
    issues = []
    ignore_substrings = [
        "DevTools listening on",
        "Fontconfig",
        "SharedImageManager",
        "GLES2",
        "swiftshader",
        "GPU process",
        "viz_main_impl",
        "nss_util",
        "dbus",
        "policy_loader",
        "sandbox",
        "mach_port",
        "NSWindow",
        "CoreText",
        "DEPRECATED_ENDPOINT",
        "bytes written to file",
        "Check failed: false",
        "GCM",
        "registration_request",
        "google_apis",
        "device_event_log",
        "usb_service",
        "bluetooth",
    ]
    for raw_line in stderr_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if any(ig in line for ig in ignore_substrings):
            continue
        if (
            "CONSOLE" in line
            or "Uncaught " in line
            or "TypeError" in line
            or "ReferenceError" in line
            or "SyntaxError" in line
            or "Failed to load resource" in line
            or "MathJax" in line
            or "http://127.0.0.1" in line
        ):
            issues.append(line)
    return issues


def run_chrome_checks(
    site_root: Path,
    filenames: list[str],
    budget_ms: int,
    screenshots_dir: Path | None,
    shot_pages: list[str],
) -> tuple[dict[str, dict], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    results: dict[str, dict] = {}

    if not CHROME_BIN.exists():
        errors.append(f"Chrome binary not found at {CHROME_BIN}")
        return results, errors, warnings

    server, port = start_local_server(REPO_ROOT)
    rel_site = site_root.relative_to(REPO_ROOT).as_posix()

    try:
        for fname in filenames:
            fpath = site_root / fname
            if not fpath.exists():
                continue
            QuietTrackingHandler.http_errors.clear()
            url = f"http://127.0.0.1:{port}/{rel_site}/{fname}"
            cmd = [
                str(CHROME_BIN),
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--enable-logging=stderr",
                "--log-level=2",
                f"--virtual-time-budget={budget_ms}",
                "--dump-dom",
                url,
            ]
            proc = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=60,
            )
            dom = proc.stdout
            http_errs = list(QuietTrackingHandler.http_errors)
            console_errs = filter_chrome_console_errors(proc.stderr)

            mjx_containers = len(re.findall(r"<mjx-container\b", dom))
            merror_tags = re.findall(
                r'<g[^>]*data-mml-node="merror"[^>]*>|<mjx-merror\b[^>]*>|data-mjx-error="[^"]+"',
                dom,
            )
            merror_count = len(merror_tags)
            if "Math input error" in dom and merror_count == 0:
                merror_count = dom.count("Math input error")

            dom_clean = mask_blocks(
                dom, ("script", "style", "pre", "code", "svg", "mjx-container")
            )
            dom_text = re.sub(r"<[^>]+>", " ", dom_clean)
            unrendered_matches = [m.group(0) for m in UNRENDERED_TEX_PATTERN.finditer(dom_text)]

            results[fname] = {
                "mjx_containers": mjx_containers,
                "merror_count": merror_count,
                "unrendered_tex": len(unrendered_matches),
                "console_errors": len(console_errs),
                "http_errors": len(http_errs),
            }

            if proc.returncode != 0:
                errors.append(f"{owner_tag(fname)} {fname}: Chrome exited with code {proc.returncode}")
            if http_errs:
                errors.append(f"{owner_tag(fname)} {fname}: HTTP errors during load: {http_errs}")
            if console_errs:
                errors.append(
                    f"{owner_tag(fname)} {fname}: Chrome console errors ({len(console_errs)}): {console_errs[:3]}"
                )
            if merror_count > 0:
                snippets = re.findall(
                    r'(?:data-mjx-error="[^"]+")|(?:data-mml-node="merror"[^>]*>[\s\S]{0,220})|(?:<mjx-merror[\s\S]{0,220})',
                    dom,
                )
                clean_snips = [re.sub(r"<[^>]+>", " ", s).strip()[:90] for s in snippets[:5]]
                errors.append(
                    f"{owner_tag(fname)} {fname}: {merror_count} mjx-merror node(s): {clean_snips}"
                )
            if unrendered_matches:
                errors.append(
                    f"{owner_tag(fname)} {fname}: {len(unrendered_matches)} unrendered TeX token(s): {unrendered_matches[:8]}"
                )
            if fname != "index.html" and mjx_containers == 0:
                errors.append(
                    f"{owner_tag(fname)} {fname}: 0 <mjx-container> rendered (MathJax failed to typeset?)"
                )

        if screenshots_dir is not None:
            screenshots_dir.mkdir(parents=True, exist_ok=True)
            for fname in shot_pages:
                if fname not in filenames or not (site_root / fname).exists():
                    continue
                url = f"http://127.0.0.1:{port}/{rel_site}/{fname}"
                out_png = screenshots_dir / f"l10_{fname.replace('.html', '')}.png"
                cmd = [
                    str(CHROME_BIN),
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--window-size=1440,2600",
                    f"--virtual-time-budget={budget_ms}",
                    f"--screenshot={out_png}",
                    url,
                ]
                proc = subprocess.run(
                    cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60
                )
                if proc.returncode != 0 or not out_png.exists():
                    warnings.append(f"Screenshot failed for {fname}: rc={proc.returncode}")
                else:
                    print(f"SCREENSHOT: {out_png} ({out_png.stat().st_size / 1024:.1f} KB)")
    finally:
        server.shutdown()
        server.server_close()

    return results, errors, warnings


def check_file(
    path: Path,
    file_ids: dict[str, set[str]],
    canonical_sidebar: str | None,
    trace_steps: list[dict],
    allows_single_dollar: bool,
    full_audit: bool,
    errors: list[str],
    warnings: list[str],
) -> dict:
    text = path.read_text(encoding="utf-8")
    fname = path.name
    tag = owner_tag(fname)
    max_step = len(trace_steps)

    # 1. Head essentials
    if "<!DOCTYPE html>" not in text[:250] and "<!doctype html>" not in text[:250]:
        errors.append(f"{tag} {fname}: missing <!DOCTYPE html>")
    if 'name="viewport"' not in text:
        errors.append(f"{tag} {fname}: missing viewport meta")
    if 'href="style.css"' not in text:
        errors.append(f"{tag} {fname}: missing style.css link")
    if 'src="math.js"' not in text:
        errors.append(f"{tag} {fname}: missing math.js script")
    if 'src="vendor/tex-svg.js"' not in text:
        errors.append(f"{tag} {fname}: missing vendor/tex-svg.js script")

    # 2. Balanced HTML tags
    checker = TagBalanceChecker()
    checker.feed(text)
    tag_errs = checker.finish()
    for te in tag_errs[:5]:
        errors.append(f"{tag} {fname}: HTML tag error: {te}")
    if len(tag_errs) > 5:
        errors.append(f"{tag} {fname}: ... and {len(tag_errs) - 5} more HTML tag errors")

    # 3. Sidebar active link, nav completeness & byte-identical structure
    aside_m = re.search(r'<aside\s+class="sidebar"[^>]*>([\s\S]*?)</aside>', text)
    if not aside_m:
        errors.append(f'{tag} {fname}: missing <aside class="sidebar">')
    else:
        aside_html = aside_m.group(1)
        active_links = re.findall(
            r'<a\s+[^>]*href="([^"]+)"[^>]*class="[^"]*\bactive\b[^"]*"|<a\s+[^>]*class="[^"]*\bactive\b[^"]*"[^>]*href="([^"]+)"',
            aside_html,
        )
        active_hrefs = [a or b for a, b in active_links]
        if active_hrefs != [fname]:
            errors.append(
                f"{tag} {fname}: sidebar active mismatch: {active_hrefs} (expected {[fname]})"
            )
        nav_m = re.search(r"<nav[^>]*>([\s\S]*?)</nav>", aside_html)
        if not nav_m:
            errors.append(f"{tag} {fname}: missing <nav> inside sidebar")
        else:
            nav_hrefs = re.findall(r'href="([^"]+)"', nav_m.group(1))
            local_nav_hrefs = [h for h in nav_hrefs if h in ALL_HTML]
            if local_nav_hrefs != ALL_HTML:
                errors.append(
                    f"{tag} {fname}: sidebar <nav> module links mismatch: got {local_nav_hrefs}"
                )
        if canonical_sidebar is not None and fname != "index.html":
            norm_aside = extract_normalized_sidebar(text)
            if norm_aside != canonical_sidebar:
                diff_lines = list(
                    difflib.unified_diff(
                        canonical_sidebar.splitlines(),
                        (norm_aside or "").splitlines(),
                        fromfile="index.html sidebar",
                        tofile=f"{fname} sidebar",
                        n=1,
                        lineterm="",
                    )
                )
                snippet = " | ".join(diff_lines[2:8]) if len(diff_lines) > 2 else "whitespace diff"
                errors.append(
                    f'{tag} {fname}: sidebar not byte-identical to index.html (ignoring class="active"): {snippet}'
                )

    # 4. Check all <a href> (broken local targets, anchors, trace step links & stale lecture refs)
    aside_span = aside_m.span() if aside_m else (-1, -1)
    cited_steps: set[int] = set()
    out_of_range_steps: list[tuple[int, int, str]] = []
    for m in re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>', text):
        href_raw = m.group(1)
        href = href_raw.replace("&amp;", "&")
        inner = m.group(2)
        line_no = offset_to_line(text, m.start())
        in_sidebar = aside_span[0] <= m.start() < aside_span[1]
        if href == "#":
            errors.append(f'{tag} {fname}:{line_no}: placeholder href="#"')
            continue
        if href.startswith(("http://", "https://", "mailto:", "javascript:")):
            # Flag stale links to earlier lecture traces
            if re.search(r"lecture_0[1-9]\.json", href):
                errors.append(
                    f'{tag} {fname}:{line_no}: stale non-L10 trace href "{href}" (expected lecture_10.json)'
                )
            if "lecture_10.json" in href:
                sm = re.search(r"[?&]step=(\d+)", href)
                if not sm:
                    # Allow base trace URL without step only on index.html
                    if fname != "index.html":
                        errors.append(f'{tag} {fname}:{line_no}: trace link missing step=N: {href}')
                else:
                    step_num = int(sm.group(1))
                    if step_num < 1 or (max_step > 0 and step_num > max_step):
                        errors.append(
                            f"{tag} {fname}:{line_no}: trace step {step_num} out of valid range [1, {max_step}]"
                        )
                    elif not in_sidebar:
                        cited_steps.add(step_num)
                        if fname in EXPECTED_TRACE_RANGES:
                            lo, hi = EXPECTED_TRACE_RANGES[fname]
                            if not (lo <= step_num <= hi):
                                fn_name = ""
                                if trace_steps:
                                    stk = trace_steps[step_num - 1].get("stack", [])
                                    fn_name = stk[-1].get("function_name", "") if stk else ""
                                out_of_range_steps.append((line_no, step_num, fn_name))

                    # Check chip label consistency (e.g. "step 77", "steps 70–77", "step 70-77")
                    label = re.sub(r"<[^>]+>", "", inner).strip()
                    lm = re.search(r"\bsteps?\s+(\d+)(?:\s*[–\-~]\s*(\d+))?", label, re.IGNORECASE)
                    if lm:
                        lbl_start = int(lm.group(1))
                        if lbl_start != step_num:
                            errors.append(
                                f"{tag} {fname}:{line_no}: trace chip label '{label}' mismatches href step={step_num}"
                            )
                        if lm.group(2):
                            lbl_end = int(lm.group(2))
                            if lbl_end < lbl_start or (max_step > 0 and lbl_end > max_step):
                                errors.append(
                                    f"{tag} {fname}:{line_no}: trace chip range '{label}' invalid"
                                )
            continue

        base, _sep, frag = href.partition("#")
        target = (path.parent / unquote(base)).resolve() if base else path.resolve()
        if base and not target.exists():
            if not (not full_audit and target.parent == SITE_ROOT.resolve() and target.name in ALL_HTML):
                errors.append(f'{tag} {fname}:{line_no}: broken href "{href}" -> {target}')
        if (
            frag
            and target.suffix == ".html"
            and target.parent == SITE_ROOT.resolve()
            and target.name in file_ids
        ):
            if frag not in file_ids[target.name]:
                errors.append(
                    f'{tag} {fname}:{line_no}: broken anchor "{href}" (id "{frag}" not in {target.name})'
                )

    # Check <link href>
    for m in re.finditer(r'<link\b[^>]*href="([^"]+)"', text):
        href = m.group(1)
        line_no = offset_to_line(text, m.start())
        if not href.startswith(("http://", "https://", "data:")):
            if not (path.parent / unquote(href)).resolve().exists():
                errors.append(f'{tag} {fname}:{line_no}: broken <link> href "{href}"')

    # 5. Check all src attributes & track local images referenced
    local_imgs_used: set[str] = set()
    for m in re.finditer(r'\bsrc="([^"]+)"', text):
        src = m.group(1)
        line_no = offset_to_line(text, m.start())
        if not src.startswith(("http://", "https://", "data:")):
            resolved = (path.parent / unquote(src)).resolve()
            if not resolved.exists():
                errors.append(f'{tag} {fname}:{line_no}: broken src "{src}"')
            if src.startswith("images/"):
                local_imgs_used.add(src)
        elif fname != "index.html" and src.startswith(("http://", "https://")):
            warnings.append(f'{tag} {fname}:{line_no}: external image/script src "{src}" (offline reliability risk)')

    # 6. Inline <svg> XML well-formedness & ban on LaTeX inside <svg>
    svg_matches = list(re.finditer(r"<svg\b[\s\S]*?</svg>", text))
    for idx, sm in enumerate(svg_matches, 1):
        svg_str = sm.group(0)
        line_no = offset_to_line(text, sm.start())
        if "viewBox=" not in svg_str:
            warnings.append(f"{tag} {fname}:{line_no}: SVG #{idx} missing viewBox")
        try:
            ET.fromstring(svg_str)
        except ET.ParseError as e:
            errors.append(f"{tag} {fname}:{line_no}: SVG #{idx} XML parse error: {e}")
        latex_hits = [lm.group(0) for lm in SVG_LATEX_PATTERNS.finditer(svg_str)]
        if latex_hits:
            errors.append(
                f"{tag} {fname}:{line_no}: SVG #{idx} contains forbidden LaTeX tokens {latex_hits[:5]}"
            )

    # 7. MathJax checks
    masked_no_code = mask_blocks(text, ("script", "style", "pre", "code"))
    for fm in FORBIDDEN_MATHJAX_CMDS.finditer(masked_no_code):
        line_no = offset_to_line(masked_no_code, fm.start())
        errors.append(
            f'{tag} {fname}:{line_no}: forbidden offline-missing MathJax command "{fm.group(0)}"'
        )

    body_clean = mask_blocks(text, ("script", "style", "pre", "code", "svg"))
    open_inline = len(re.findall(r"(?<!\\)\\\(", body_clean))
    close_inline = len(re.findall(r"(?<!\\)\\\)", body_clean))
    open_disp = len(re.findall(r"(?<!\\)\\\[", body_clean))
    close_disp = len(re.findall(r"(?<!\\)\\\]", body_clean))
    ddollar = len(re.findall(r"(?<!\\)\$\$", body_clean))
    if open_inline != close_inline:
        errors.append(f"{tag} {fname}: unbalanced \\( ({open_inline}) vs \\) ({close_inline})")
    if open_disp != close_disp:
        errors.append(f"{tag} {fname}: unbalanced \\[ ({open_disp}) vs \\] ({close_disp})")
    if ddollar > 0:
        errors.append(
            f"{tag} {fname}: found {ddollar} $$ delimiter(s) (L10 spec requires \\(...\\) and \\[...\\] ONLY)"
        )

    if not allows_single_dollar:
        no_dd = re.sub(r"\$\$[\s\S]*?\$\$", lambda m: re.sub(r"[^\n]", " ", m.group(0)), body_clean)
        no_tags = re.sub(r"<[^>]+>", lambda m: re.sub(r"[^\n]", " ", m.group(0)), no_dd)
        stray_hits: list[tuple[int, str]] = []
        for dm in STRAY_DOLLAR_TEX.finditer(no_tags):
            inner = dm.group(1)
            if re.search(r"[\u4e00-\u9fff]", inner) and "\\text" not in inner:
                continue
            stray_hits.append((offset_to_line(no_tags, dm.start()), dm.group(0)))
        for dm in STRAY_SIMPLE_DOLLAR_VAR.finditer(no_tags):
            val = dm.group(1)
            if not re.fullmatch(r"\d+[KMBTkmbt]?", val):
                stray_hits.append((offset_to_line(no_tags, dm.start()), dm.group(0)))
        if stray_hits:
            unique_hits = sorted(set(stray_hits))
            sample = [f"L{ln}:{txt}" for ln, txt in unique_hits[:5]]
            errors.append(
                f"{tag} {fname}: found {len(unique_hits)} stray $...$ math delimiter(s) (use \\(...\\)): {sample}"
            )

    # 8. Metrics, module-specific checks, required images & factual anchors
    main_m = re.search(r"<main[^>]*>([\s\S]*?)</main>", text)
    main_html = main_m.group(1) if main_m else text
    main_no_svg = mask_blocks(main_html, ("script", "style", "svg"))
    main_text = re.sub(r"<[^>]+>", " ", main_no_svg)
    cjk = len(re.findall(r"[\u4e00-\u9fff]", main_text))
    h2s = len(re.findall(r"<h2\b", main_html))
    cards = len(re.findall(r'class="[^"]*\bpaper-card\b[^"]*"', text))
    tables = len(re.findall(r"<table\b", main_html))
    quizzes, all_details = count_quizzes(main_html)
    size_kb = round(path.stat().st_size / 1024.0, 1)

    if fname != "index.html":
        nf_m = re.search(r'<div\s+class="nav-footer"[^>]*>([\s\S]*?)</div>', text)
        if not nf_m:
            errors.append(f"{tag} {fname}: missing .nav-footer")
        else:
            nf_hrefs = re.findall(r'href="([^"]+)"', nf_m.group(1))
            if nf_hrefs != EXPECTED_NAV[fname]:
                errors.append(
                    f"{tag} {fname}: .nav-footer mismatch {nf_hrefs} != {EXPECTED_NAV[fname]}"
                )

        if size_kb < 35.0:
            errors.append(f"{tag} {fname}: file size {size_kb:.1f} KB < 35 KB (too shallow)")
        elif size_kb < 50.0:
            warnings.append(f"{tag} {fname}: file size {size_kb:.1f} KB < 50 KB target")

        if cjk < 4500:
            errors.append(f"{tag} {fname}: CJK char count {cjk} < 4500")
        elif cjk < 6500:
            warnings.append(f"{tag} {fname}: CJK char count {cjk} < 6500 target")

        if h2s < 4:
            errors.append(f"{tag} {fname}: only {h2s} <h2> sections (< 4)")

        min_quizzes = 6 if fname == "module_10.html" else 5
        if quizzes < min_quizzes:
            errors.append(
                f"{tag} {fname}: only {quizzes} quiz <details> (< {min_quizzes} required; total <details>={all_details})"
            )

        if len(svg_matches) < 1:
            errors.append(f"{tag} {fname}: missing inline SVG diagram")
        elif len(svg_matches) < 2:
            warnings.append(f"{tag} {fname}: only {len(svg_matches)} inline SVG (2+ recommended)")

        if tables < 1:
            warnings.append(f"{tag} {fname}: no comparison <table> found")
        if cards < 1 and fname in (
            "module_04.html",
            "module_05.html",
            "module_06.html",
            "module_07.html",
            "module_08.html",
            "module_09.html",
            "module_10.html",
        ):
            warnings.append(f"{tag} {fname}: no .paper-card found")
        if (open_inline + open_disp) == 0:
            errors.append(f"{tag} {fname}: no MathJax formulas found")

        # Trace step coverage & range validation
        lo, hi = EXPECTED_TRACE_RANGES[fname]
        in_range_steps = sorted(s for s in cited_steps if lo <= s <= hi)
        if not in_range_steps:
            errors.append(
                f"{tag} {fname}: no trace step chips in expected range {lo}..{hi} (cited: {sorted(cited_steps)})"
            )
        if out_of_range_steps:
            sample_oor = [f"L{ln}:step {st}({fn})" for ln, st, fn in out_of_range_steps[:6]]
            warnings.append(
                f"{tag} {fname}: {len(out_of_range_steps)} trace step(s) outside primary range {lo}..{hi} (verify intentional cross-ref): {sample_oor}"
            )

        # Required local images for this module
        for req_img in MODULE_REQUIRED_IMAGES.get(fname, []):
            if req_img not in local_imgs_used:
                errors.append(f"{tag} {fname}: missing required figure <img src=\"{req_img}\">")

        # Factual anchor verification
        for desc, pat in MODULE_FACT_CHECKS.get(fname, []):
            if not re.search(pat, main_html):
                errors.append(f"{tag} {fname}: missing expected factual detail [{desc}]")

    return {
        "size_kb": size_kb,
        "cjk": cjk,
        "h2": h2s,
        "tables": tables,
        "cards": cards,
        "svgs": len(svg_matches),
        "imgs": len(local_imgs_used),
        "quizzes": quizzes,
        "trace_steps": sorted(cited_steps),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CS336 Lecture 10 site_l10/")
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional subset of HTML filenames (e.g. module_01.html) to audit",
    )
    parser.add_argument(
        "--browser",
        action="store_true",
        help="Run headless Chrome DOM, HTTP 404, console error & MathJax rendering check",
    )
    parser.add_argument(
        "--budget",
        type=int,
        default=8000,
        help="Chrome virtual-time-budget in ms (default 8000)",
    )
    parser.add_argument(
        "--screenshots",
        type=Path,
        default=None,
        help="Optional directory to save screenshots during --browser",
    )
    parser.add_argument(
        "--shot-pages",
        nargs="+",
        default=ALL_HTML,
        help="Pages to screenshot when --screenshots is set (default: all 11 pages)",
    )
    parser.add_argument("--json", type=Path, default=None, help="Optional JSON report path")
    args = parser.parse_args()

    target_names = args.files if args.files else ALL_HTML
    full_audit = set(target_names) == set(ALL_HTML)

    errors: list[str] = []
    warnings: list[str] = []

    # 1. Core assets & copied images
    for asset in REQUIRED_ASSETS:
        p = SITE_ROOT / asset
        if not p.exists():
            errors.append(f"{owner_tag(asset)} MISSING asset {asset}")
        elif p.stat().st_size == 0:
            errors.append(f"{owner_tag(asset)} EMPTY asset {asset}")

    check_style_css(SITE_ROOT, errors, warnings)

    if full_audit or "index.html" in target_names:
        missing_imgs = [img for img in REQUIRED_IMAGES if not (SITE_ROOT / img).exists()]
        if missing_imgs:
            errors.append(
                f"[l10-scaffold] MISSING {len(missing_imgs)}/{len(REQUIRED_IMAGES)} local images in site_l10/images/: {missing_imgs[:8]}"
            )

    # 2. Load lecture_10.json trace
    trace_steps = load_trace()
    if not trace_steps:
        errors.append(f"Could not load trace file {TRACE_PATH}")

    # 3. Preload IDs across all existing HTML files + canonical sidebar from index.html
    file_ids: dict[str, set[str]] = {}
    canonical_sidebar: str | None = None
    index_path = SITE_ROOT / "index.html"
    if index_path.exists():
        canonical_sidebar = extract_normalized_sidebar(index_path.read_text(encoding="utf-8"))

    for fname in ALL_HTML:
        p = SITE_ROOT / fname
        if not p.exists():
            if fname in target_names:
                errors.append(f"{owner_tag(fname)} MISSING file {fname}")
            continue
        txt = p.read_text(encoding="utf-8")
        id_lines: dict[str, list[int]] = {}
        for m in re.finditer(r'\bid="([^"]+)"', txt):
            id_lines.setdefault(m.group(1), []).append(offset_to_line(txt, m.start()))
        file_ids[fname] = set(id_lines.keys())
        if fname in target_names:
            for id_val, lines in sorted(id_lines.items()):
                if len(lines) > 1:
                    errors.append(
                        f'{owner_tag(fname)} {fname}: duplicate id="{id_val}" at lines {lines}'
                    )

    allows_single_dollar = mathjs_allows_single_dollar(SITE_ROOT)
    if allows_single_dollar:
        errors.append(
            "[l10-scaffold] math.js enables single-dollar inlineMath (L10 spec requires \\(...\\) only)"
        )

    module_stats: dict[str, dict] = {}
    all_steps: set[int] = set()
    existing_targets: list[str] = []

    for fname in target_names:
        p = SITE_ROOT / fname
        if not p.exists():
            continue
        existing_targets.append(fname)
        st = check_file(
            p,
            file_ids,
            canonical_sidebar,
            trace_steps,
            allows_single_dollar,
            full_audit,
            errors,
            warnings,
        )
        module_stats[fname] = st
        all_steps.update(st["trace_steps"])

    # 4. Headless Chrome check
    chrome_results: dict[str, dict] = {}
    if args.browser and existing_targets:
        c_res, c_errs, c_warns = run_chrome_checks(
            SITE_ROOT,
            existing_targets,
            budget_ms=args.budget,
            screenshots_dir=args.screenshots,
            shot_pages=args.shot_pages,
        )
        chrome_results = c_res
        errors.extend(c_errs)
        warnings.extend(c_warns)

    # 5. Formatted report
    print("=" * 132)
    print(
        f'{"File":15s} | {"KB":>6s} | {"CJK":>6s} | {"H2":>2s} | {"Tbl":>3s} | {"SVG":>3s} | '
        f'{"Img":>3s} | {"Card":>4s} | {"Quiz":>4s} | {"Step":>4s} | {"MJX":>4s} | {"MErr":>4s} | {"UnTex":>5s} | {"ConErr":>6s}'
    )
    print("-" * 132)
    total_cjk = 0
    total_svgs = 0
    total_imgs = 0
    total_cards = 0
    total_quizzes = 0
    mod_count = 0

    for fname in target_names:
        st = module_stats.get(fname)
        if not st:
            print(f"{fname:15s} | MISSING")
            continue
        cr = chrome_results.get(fname, {})
        mjx_s = str(cr["mjx_containers"]) if "mjx_containers" in cr else "-"
        merr_s = str(cr["merror_count"]) if "merror_count" in cr else "-"
        utex_s = str(cr["unrendered_tex"]) if "unrendered_tex" in cr else "-"
        cerr_s = str(cr["console_errors"]) if "console_errors" in cr else "-"
        print(
            f'{fname:15s} | {st["size_kb"]:6.1f} | {st["cjk"]:6d} | {st["h2"]:2d} | {st["tables"]:3d} | '
            f'{st["svgs"]:3d} | {st["imgs"]:3d} | {st["cards"]:4d} | {st["quizzes"]:4d} | {len(st["trace_steps"]):4d} | '
            f"{mjx_s:>4s} | {merr_s:>4s} | {utex_s:>5s} | {cerr_s:>6s}"
        )
        if fname != "index.html":
            mod_count += 1
            total_cjk += st["cjk"]
            total_svgs += st["svgs"]
            total_imgs += st["imgs"]
            total_cards += st["cards"]
            total_quizzes += st["quizzes"]

    print("=" * 132)
    avg_cjk = total_cjk // mod_count if mod_count else 0
    total_mjx = sum(v.get("mjx_containers", 0) for v in chrome_results.values())
    print(
        f"MODULES: {mod_count}/10 | Total CJK={total_cjk:,} (avg {avg_cjk:,}/mod) | "
        f"SVGs={total_svgs} | Local Imgs={total_imgs} | Cards={total_cards} | Quizzes={total_quizzes} | "
        f"Unique trace steps={len(all_steps)}/{len(trace_steps)} | Rendered MJX={total_mjx}"
    )
    print("-" * 132)
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:  ", e)
    print(f"RESULT: {len(errors)} errors, {len(warnings)} warnings")

    if args.json is not None:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps(
                {
                    "modules": module_stats,
                    "chrome": chrome_results,
                    "trace_steps": sorted(all_steps),
                    "errors": errors,
                    "warnings": warnings,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
