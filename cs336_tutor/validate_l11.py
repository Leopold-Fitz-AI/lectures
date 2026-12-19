#!/usr/bin/env python3
"""Comprehensive static + factual + headless Chrome MathJax QA validator for CS336 Lecture 11 (site_l11/)."""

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
SITE_ROOT = REPO_ROOT / "cs336_tutor" / "site_l11"
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PDF_NAME = "lecture_11.pdf"
PDF_TOTAL_PAGES = 58

MODULE_FILES = [f"module_{i:02d}.html" for i in range(1, 9)]
ALL_HTML = ["index.html"] + MODULE_FILES
REQUIRED_ASSETS = ["style.css", "math.js", "vendor/tex-svg.js"]

OWNER_MAP = {
    "index.html": "l11-scaffold",
    "style.css": "l11-scaffold",
    "math.js": "l11-scaffold",
    "vendor/tex-svg.js": "l11-scaffold",
    "module_01.html": "l11-p1",
    "module_02.html": "l11-p1",
    "module_03.html": "l11-p2",
    "module_04.html": "l11-p2",
    "module_05.html": "l11-p3",
    "module_06.html": "l11-p3",
    "module_07.html": "l11-p4",
    "module_08.html": "l11-p4",
}

EXPECTED_NAV = {
    "module_01.html": ["index.html", "module_02.html"],
    "module_02.html": ["module_01.html", "module_03.html"],
    "module_03.html": ["module_02.html", "module_04.html"],
    "module_04.html": ["module_03.html", "module_05.html"],
    "module_05.html": ["module_04.html", "module_06.html"],
    "module_06.html": ["module_05.html", "module_07.html"],
    "module_07.html": ["module_06.html", "module_08.html"],
    "module_08.html": ["module_07.html", "index.html"],
}

EXPECTED_PDF_RANGES: dict[str, tuple[int, int]] = {
    "module_01.html": (1, 12),
    "module_02.html": (13, 18),
    "module_03.html": (19, 24),
    "module_04.html": (25, 30),
    "module_05.html": (31, 41),
    "module_06.html": (42, 43),
    "module_07.html": (44, 51),
    "module_08.html": (52, 58),
}

# Ground-truth factual anchors per module (cross-checked against lecture_11.pdf & slide PNGs)
MODULE_FACT_CHECKS: dict[str, list[tuple[str, str]]] = {
    "module_01.html": [
        ("MiniCPM paper (Hu et al. 2024)", r"MiniCPM"),
        ("scale_emb = 12", r"scale_emb[\s=\\,:`]*12"),
        ("scale_depth = 1.4", r"scale_depth[\s=\\,:`]*1\.4"),
        ("init_std = 0.1", r"init_std[\s=\\,:`]*0\.1"),
        ("lr = 0.01", r"(?:lr|\\eta)[\s=\\,:`]*0\.01|0\.01"),
        ("Batch size sweep scales 9M / 30M / 170M", r"9\s*M[\s\S]*30\s*M[\s\S]*170\s*M|170\s*M"),
    ],
    "module_02.html": [
        ("WSD (Warmup-Stable-Decay)", r"WSD|Warmup[\s–\-]+Stable[\s–\-]+Decay"),
        ("~10% decay phase", r"10\s*%|10\\%"),
        ("Chinchilla Method 1 & Method 3", r"(?:Method\s*1|方法\s*1)[\s\S]*(?:Method\s*3|方法\s*3)|(?:Method\s*3|方法\s*3)[\s\S]*(?:Method\s*1|方法\s*1)"),
        ("High data-to-model ratio (95.60 on Ultratext)", r"95\.6|192"),
    ],
    "module_03.html": [
        ("DeepSeek LLM (7B & 67B)", r"DeepSeek[\s\S]*67\s*B|67\s*B"),
        ("0.25% near-optimal error band", r"0\.25\s*%|0\.25\\%"),
        ("Multi-step LR decay (31.6% at 80%, 10% at 90%)", r"31\.6|80\s*%[\s\S]*90\s*%"),
        ("Non-embedding FLOPs/token M / IsoFLOPs", r"IsoFLOP|非嵌入|non-embedding"),
    ],
    "module_04.html": [
        ("Qwen 2.5 / Qwen 3", r"Qwen"),
        ("Kimi K2 sparsity scaling", r"Kimi\s*K2"),
        ("Hunyuan-Large 96:1 ratio", r"Hunyuan[\s\S]*96|96\s*[:：]\s*1"),
        ("Llama 3 39:1 ratio", r"Llama\s*3[\s\S]*39|39\s*[:：]\s*1"),
        ("MiniMax-01 Lightning Attention", r"MiniMax"),
    ],
    "module_05.html": [
        ("StepFun 2025 empirical study", r"StepFun"),
        ("Observation 1: convex (log B, log lr) bowl", r"(?:Observation|观察|发现)\s*1"),
        ("Observation 2: batch size vs D", r"(?:Observation|观察|发现)\s*2"),
        ("Observation 3: MoE / dataset robustness", r"(?:Observation|观察|发现)\s*3"),
        ("William Held optimizer scaling blow-up", r"William\s*Held|Held"),
    ],
    "module_06.html": [
        ("Muon (MomentUm Orthogonalized by Newton-schulz)", r"Muon|Newton[\s–\-]+Schulz"),
        ("Spectral norm / polar factor UV^T", r"谱范数|spectral\s+norm|U\s*V\^T|UV\^"),
        ("Quintic coefficients (3.4445, -4.7750, 2.0315)", r"3\.4445"),
        ("Moonlight / Kimi K2 MuonClip", r"Kimi\s*K2|Moonlight"),
    ],
    "module_07.html": [
        ("CerebrasGPT (Dey et al. 2023)", r"CerebrasGPT|Cerebras"),
        ("Assertion A1 (init activation O(1))", r"A1"),
        ("Assertion A2 (update O(1) feature learning)", r"A2"),
        ("Spectral norm / matrix concentration derivation", r"谱范数|spectral|矩阵集中|concentration|CLT|中心极限定理"),
        ("SGD eta_l = Theta(n_l/n_{l-1}) and Adam 1/n_{l-1}", r"n_l\s*/\s*n_\{?l-1\}?|\\frac\{n_l\}\{n_\{l-1\}\}"),
    ],
    "module_08.html": [
        ("Learnable RMSNorm gain failure", r"RMSNorm"),
        ("Exotic Sign-based optimizer failure", r"Sign|Lion|符号"),
        ("Weight decay 0.1 failure", r"0\.1"),
        ("Scaling in the Wild recap", r"Scaling\s+in\s+the\s+Wild|工业缩放|总复盘"),
    ],
}

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

FORBIDDEN_MATHJAX_CMDS = re.compile(
    r"\\(?:cancelto|cancel|bcancel|xcancel|enclose|bbox|require|color|textcolor|colorbox|fcolorbox|definecolor)\b"
)

# In MathJax v3 without textmacros active, \_ inside \text{...} renders a literal backslash!
TEXT_ESCAPED_UNDERSCORE = re.compile(r"\\text\{[^{}]*\\_[^{}]*\}")

BASE_L11_MACROS = [
    "muP", "SP", "WSD", "Muon", "AdamW", "SGD", "RMSNorm", "SwiGLU",
    "Nopt", "Dopt", "Copt", "Bopt", "Bcrit", "lropt", "FLOPs",
    "Eirred", "Var", "MSE", "KL", "tr", "opnorm", "Frob",
]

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


def load_mathjs_macros(root: Path) -> list[str]:
    macros = list(BASE_L11_MACROS)
    math_js = root / "math.js"
    if math_js.exists():
        txt = math_js.read_text(encoding="utf-8")
        m = re.search(r"macros\s*:\s*\{([\s\S]*?)\}", txt)
        if m:
            for km in re.finditer(r"['\"]?([A-Za-z][A-Za-z0-9]*)['\"]?\s*:", m.group(1)):
                name = km.group(1)
                if name not in macros:
                    macros.append(name)
    return macros


def build_tex_patterns(macros: list[str]) -> tuple[re.Pattern[str], re.Pattern[str]]:
    macro_alt = "|".join(re.escape(m) for m in macros)
    svg_pat = re.compile(
        r"(\\\(|\\\)|\\\[|\\\]|\$\$|"
        r"\\(?:times|frac|sum|prod|sqrt|cdot|leq|geq|neq|approx|infty|text|mathrm|mathbf|"
        r"operatorname|mathbb|alpha|beta|gamma|delta|sigma|theta|lambda|mu|pi|eta|Theta|Omega|"
        rf"rightarrow|leftarrow|to|{macro_alt})\b)"
    )
    unrendered_pat = re.compile(
        r"(\\\(|\\\)|\\\[|\\\]|\$\$|"
        r"\\(?:frac|sum|prod|sqrt|operatorname|mathbb|mathrm|mathbf|times|approx|leq|geq|infty|cdot|"
        rf"Theta|Omega|eta|alpha|beta|gamma|sigma|lambda|{macro_alt})\b)"
    )
    return svg_pat, unrendered_pat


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
    if re.search(r"\.diagram-box\s+svg\b", css):
        errors.append(
            "[l11-scaffold] style.css: uses descendant selector `.diagram-box svg` instead of direct-child `.diagram-box > svg` (breaks inline MathJax SVGs in .diagram-cap)"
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
    unrendered_pat: re.Pattern[str],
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
            unrendered_matches = [m.group(0) for m in unrendered_pat.finditer(dom_text)]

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
                out_png = screenshots_dir / f"l11_{fname.replace('.html', '')}.png"
                cmd = [
                    str(CHROME_BIN),
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--window-size=1440,2800",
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
    allows_single_dollar: bool,
    full_audit: bool,
    svg_latex_pat: re.Pattern[str],
    errors: list[str],
    warnings: list[str],
) -> dict:
    text = path.read_text(encoding="utf-8")
    fname = path.name
    tag = owner_tag(fname)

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

    # 4. Check all <a href> (broken local targets, anchors, PDF p.N validity & chip label consistency)
    pdf_pages: set[int] = set()
    for m in re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>', text):
        href = m.group(1)
        inner = m.group(2)
        line_no = offset_to_line(text, m.start())
        if href == "#":
            errors.append(f'{tag} {fname}:{line_no}: placeholder href="#"')
            continue
        if href.startswith(("http://", "https://", "mailto:", "javascript:")):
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

        # Flag accidental copy-paste links to earlier lecture PDFs inside modules
        if fname != "index.html" and re.search(r"lecture_(?:0[1-9]|10)\.pdf", href):
            errors.append(
                f'{tag} {fname}:{line_no}: stale non-L11 PDF href "{href}" (expected {PDF_NAME})'
            )

        # PDF page link validation
        pm = re.search(rf"{re.escape(PDF_NAME)}#page=(\d+)", href)
        if pm:
            pnum = int(pm.group(1))
            if not (1 <= pnum <= PDF_TOTAL_PAGES):
                errors.append(
                    f"{tag} {fname}:{line_no}: PDF page {pnum} out of valid range [1, {PDF_TOTAL_PAGES}]"
                )
            else:
                pdf_pages.add(pnum)
            label = re.sub(r"<[^>]+>", "", inner).strip()
            lm = re.search(r"\bp\.\s*(\d+)(?:\s*[–\-~]\s*(\d+))?", label, re.IGNORECASE)
            if lm:
                lbl_start = int(lm.group(1))
                if lbl_start != pnum:
                    errors.append(
                        f"{tag} {fname}:{line_no}: PDF chip label '{label}' mismatches href #page={pnum}"
                    )
                if lm.group(2):
                    lbl_end = int(lm.group(2))
                    if lbl_end > PDF_TOTAL_PAGES or lbl_end < lbl_start:
                        errors.append(
                            f"{tag} {fname}:{line_no}: PDF chip range '{label}' invalid"
                        )
                    else:
                        for pg in range(lbl_start, lbl_end + 1):
                            pdf_pages.add(pg)

    # Check <link href>
    for m in re.finditer(r'<link\b[^>]*href="([^"]+)"', text):
        href = m.group(1)
        line_no = offset_to_line(text, m.start())
        if not href.startswith(("http://", "https://", "data:")):
            if not (path.parent / unquote(href)).resolve().exists():
                errors.append(f'{tag} {fname}:{line_no}: broken <link> href "{href}"')

    # 5. Check all src attributes
    for m in re.finditer(r'\bsrc="([^"]+)"', text):
        src = m.group(1)
        line_no = offset_to_line(text, m.start())
        if not src.startswith(("http://", "https://", "data:")):
            if not (path.parent / unquote(src)).resolve().exists():
                errors.append(f'{tag} {fname}:{line_no}: broken src "{src}"')
        elif fname != "index.html" and src.startswith(("http://", "https://")):
            warnings.append(f'{tag} {fname}:{line_no}: external src "{src}" (offline reliability risk)')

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
        latex_hits = [lm.group(0) for lm in svg_latex_pat.finditer(svg_str)]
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
    for tm in TEXT_ESCAPED_UNDERSCORE.finditer(masked_no_code):
        line_no = offset_to_line(masked_no_code, tm.start())
        errors.append(
            f'{tag} {fname}:{line_no}: escaped \\_ inside \\text{{...}} renders literal backslash in MathJax v3: "{tm.group(0)}" (use \\text{{a_b}} or \\mathrm{{a\\_b}} or <code>)'
        )
    # Catch stray raw Markdown backticks in HTML prose (outside <pre>/<code>/<script>/<style>/<svg>)
    prose_no_code = mask_blocks(text, ("script", "style", "pre", "code", "svg"))
    for bm in re.finditer(r"`[^`\n]{1,60}`", prose_no_code):
        line_no = offset_to_line(prose_no_code, bm.start())
        errors.append(
            f'{tag} {fname}:{line_no}: raw Markdown backticks in HTML prose: {bm.group(0)} (use <code>...</code>)'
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
            f"{tag} {fname}: found {ddollar} $$ delimiter(s) (L11 spec requires \\(...\\) and \\[...\\] ONLY)"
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
        else:
            # Also catch any leftover unescaped $ outside clear USD currency ($100, $5M, $1.2B)
            other_dollars: list[tuple[int, str]] = []
            for dm in re.finditer(r"(?<!\\)\$", no_tags):
                after = no_tags[dm.end() : dm.end() + 12]
                if not re.match(r"\d+(?:\.\d+)?\s*(?:[KMBTkmbt]|亿|万|美元|USD)?\b", after):
                    ctx = no_tags[max(0, dm.start() - 10) : dm.end() + 16].strip().replace("\n", " ")
                    other_dollars.append((offset_to_line(no_tags, dm.start()), ctx))
            if other_dollars:
                sample = [f"L{ln}:'{ctx}'" for ln, ctx in other_dollars[:5]]
                errors.append(
                    f"{tag} {fname}: found {len(other_dollars)} stray '$' character(s): {sample}"
                )

    # 8. Metrics, module-specific checks & factual anchors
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
        elif size_kb < 55.0:
            warnings.append(f"{tag} {fname}: file size {size_kb:.1f} KB < 55 KB target")

        if cjk < 4500:
            errors.append(f"{tag} {fname}: CJK char count {cjk} < 4500")
        elif cjk < 6500:
            warnings.append(f"{tag} {fname}: CJK char count {cjk} < 6500 target")

        if h2s < 4:
            errors.append(f"{tag} {fname}: only {h2s} <h2> sections (< 4)")

        min_quizzes = 6 if fname == "module_08.html" else 5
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
        if cards < 1 and fname != "module_02.html":
            warnings.append(f"{tag} {fname}: no .paper-card found")
        if (open_inline + open_disp) == 0:
            errors.append(f"{tag} {fname}: no MathJax formulas found")

        exp_lo, exp_hi = EXPECTED_PDF_RANGES[fname]
        in_range = sorted(p for p in pdf_pages if exp_lo <= p <= exp_hi)
        if not in_range:
            errors.append(
                f"{tag} {fname}: no PDF p.N links in expected range {exp_lo}..{exp_hi} (found {sorted(pdf_pages)})"
            )
        else:
            missing_in_mod = sorted(set(range(exp_lo, exp_hi + 1)) - pdf_pages)
            if missing_in_mod:
                warnings.append(
                    f"{tag} {fname}: expected PDF pages {exp_lo}..{exp_hi}, unreferenced: {missing_in_mod}"
                )

        for desc, pat in MODULE_FACT_CHECKS.get(fname, []):
            if not re.search(pat, main_html, re.IGNORECASE):
                errors.append(f"{tag} {fname}: missing expected factual detail [{desc}]")

    return {
        "size_kb": size_kb,
        "cjk": cjk,
        "h2": h2s,
        "tables": tables,
        "cards": cards,
        "svgs": len(svg_matches),
        "quizzes": quizzes,
        "pdf_pages": sorted(pdf_pages),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CS336 Lecture 11 site_l11/")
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
        help="Pages to screenshot when --screenshots is set (default: all 9 pages)",
    )
    parser.add_argument("--json", type=Path, default=None, help="Optional JSON report path")
    args = parser.parse_args()

    target_names = args.files if args.files else ALL_HTML
    full_audit = set(target_names) == set(ALL_HTML)

    errors: list[str] = []
    warnings: list[str] = []

    # 1. Core assets & CSS guard
    for asset in REQUIRED_ASSETS:
        p = SITE_ROOT / asset
        if not p.exists():
            errors.append(f"{owner_tag(asset)} MISSING asset {asset}")
        elif p.stat().st_size == 0:
            errors.append(f"{owner_tag(asset)} EMPTY asset {asset}")

    check_style_css(SITE_ROOT, errors, warnings)

    macros = load_mathjs_macros(SITE_ROOT)
    svg_latex_pat, unrendered_pat = build_tex_patterns(macros)

    # 2. Preload IDs across all existing HTML files + canonical sidebar from index.html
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
            "[l11-scaffold] math.js enables single-dollar inlineMath (L11 spec requires \\(...\\) only)"
        )

    module_stats: dict[str, dict] = {}
    all_pdf_pages: set[int] = set()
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
            allows_single_dollar,
            full_audit,
            svg_latex_pat,
            errors,
            warnings,
        )
        module_stats[fname] = st
        all_pdf_pages.update(st["pdf_pages"])

    # In full audit, check 58-page coverage across the entire site
    if full_audit:
        missing_pages = sorted(set(range(1, PDF_TOTAL_PAGES + 1)) - all_pdf_pages)
        if missing_pages:
            errors.append(
                f"Unreferenced PDF pages across site ({len(missing_pages)}/{PDF_TOTAL_PAGES}): {missing_pages}"
            )

    # 3. Headless Chrome check
    chrome_results: dict[str, dict] = {}
    if args.browser and existing_targets:
        c_res, c_errs, c_warns = run_chrome_checks(
            SITE_ROOT,
            existing_targets,
            budget_ms=args.budget,
            screenshots_dir=args.screenshots,
            shot_pages=args.shot_pages,
            unrendered_pat=unrendered_pat,
        )
        chrome_results = c_res
        errors.extend(c_errs)
        warnings.extend(c_warns)

    # 4. Formatted report
    print("=" * 124)
    print(
        f'{"File":15s} | {"KB":>6s} | {"CJK":>6s} | {"H2":>2s} | {"Tbl":>3s} | {"SVG":>3s} | '
        f'{"Card":>4s} | {"Quiz":>4s} | {"PDFp":>4s} | {"MJX":>4s} | {"MErr":>4s} | {"UnTex":>5s} | {"ConErr":>6s}'
    )
    print("-" * 124)
    total_cjk = 0
    total_svgs = 0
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
            f'{st["svgs"]:3d} | {st["cards"]:4d} | {st["quizzes"]:4d} | {len(st["pdf_pages"]):4d} | '
            f"{mjx_s:>4s} | {merr_s:>4s} | {utex_s:>5s} | {cerr_s:>6s}"
        )
        if fname != "index.html":
            mod_count += 1
            total_cjk += st["cjk"]
            total_svgs += st["svgs"]
            total_cards += st["cards"]
            total_quizzes += st["quizzes"]

    print("=" * 124)
    avg_cjk = total_cjk // mod_count if mod_count else 0
    total_mjx = sum(v.get("mjx_containers", 0) for v in chrome_results.values())
    print(
        f"MODULES: {mod_count}/8 | Total CJK={total_cjk:,} (avg {avg_cjk:,}/mod) | "
        f"SVGs={total_svgs} | Cards={total_cards} | Quizzes={total_quizzes} | "
        f"PDF pages={len(all_pdf_pages)}/{PDF_TOTAL_PAGES} | Rendered MJX={total_mjx}"
    )
    print("-" * 124)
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
                    "pdf_pages": sorted(all_pdf_pages),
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
