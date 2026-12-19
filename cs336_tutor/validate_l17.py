#!/usr/bin/env python3
"""Comprehensive static + trace + factual + headless Chrome MathJax & SVG QA validator for CS336 Lecture 17 (site_l17/)."""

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
SITE_ROOT = REPO_ROOT / "cs336_tutor" / "site_l17"
TRACE_PATH = REPO_ROOT / "var" / "traces" / "lecture_17.json"
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

MODULE_FILES = [f"module_{i:02d}.html" for i in range(1, 7)]
ALL_HTML = ["index.html"] + MODULE_FILES
REQUIRED_ASSETS = ["style.css", "math.js", "vendor/tex-svg.js"]

# All 32 local images referenced by lecture_17.py
REQUIRED_IMAGES = [
    "images/multimodality.png",
    "images/clip.png",
    "images/clip-code.png",
    "images/vit.png",
    "images/clip-efficiency.png",
    "images/siglip-code.png",
    "images/siglip-parallelism.png",
    "images/llava-gen.png",
    "images/llava-architecture.png",
    "images/llava-example.png",
    "images/llava-onevision.png",
    "images/llava-onevision-anyres.png",
    "images/llava-onevision-modalities.png",
    "images/llava-onevision-data-1.png",
    "images/llava-onevision-data-2.png",
    "images/llava-onevision-training.png",
    "images/llava-onevision-transfer-s1.png",
    "images/llava-onevision-transfer-s2.png",
    "images/llava-onevision-transfer-s8.png",
    "images/qwen-vl-stages.png",
    "images/qwen-vl-stage1.png",
    "images/qwen-vl-stage2.png",
    "images/qwen-vl-examples.png",
    "images/qwen2-vl-architecture.png",
    "images/qwen2-vl-mrope.png",
    "images/qwen2-vl-capabilities.png",
    "images/qwen3-vl.png",
    "images/qwen3-vl-pretraining.png",
    "images/qwen3-vl-results.png",
    "images/chameleon.png",
    "images/chameleon-example.png",
    "images/vq-vae.png",
]

OWNER_MAP = {
    "index.html": "l17-scaffold",
    "style.css": "l17-scaffold",
    "math.js": "l17-scaffold",
    "vendor/tex-svg.js": "l17-scaffold",
    "module_01.html": "l17-p1",
    "module_02.html": "l17-p1",
    "module_03.html": "l17-p2",
    "module_04.html": "l17-p2",
    "module_05.html": "l17-p3",
    "module_06.html": "l17-p3",
}

EXPECTED_NAV = {
    "module_01.html": ["index.html", "module_02.html"],
    "module_02.html": ["module_01.html", "module_03.html"],
    "module_03.html": ["module_02.html", "module_04.html"],
    "module_04.html": ["module_03.html", "module_05.html"],
    "module_05.html": ["module_04.html", "module_06.html"],
    "module_06.html": ["module_05.html", "index.html"],
}

# Exact 1-indexed step ranges in var/traces/lecture_17.json (235 steps total)
EXPECTED_TRACE_RANGES: dict[str, tuple[int, int]] = {
    "module_01.html": (1, 60),      # main intro (1..19) + clip (20..58) + main (59..60)
    "module_02.html": (60, 82),     # siglip (61..80) + main (60, 81..82)
    "module_03.html": (82, 143),    # llava (83..100) + main (101..102) + llava_onevision (103..141) + main (142..143)
    "module_04.html": (143, 177),   # qwen_vl (144..157) + main (158..159) + qwen2_vl (160..175) + main (176..177)
    "module_05.html": (177, 203),   # qwen3_vl (178..201) + main (202..203)
    "module_06.html": (203, 235),   # chameleon (204..228) + main Summary (229..235)
}

MODULE_REQUIRED_IMAGES: dict[str, list[str]] = {
    "module_01.html": [
        "images/multimodality.png",
        "images/clip.png",
        "images/clip-code.png",
        "images/vit.png",
        "images/clip-efficiency.png",
    ],
    "module_02.html": [
        "images/siglip-code.png",
        "images/siglip-parallelism.png",
    ],
    "module_03.html": [
        "images/llava-gen.png",
        "images/llava-architecture.png",
        "images/llava-example.png",
        "images/llava-onevision.png",
        "images/llava-onevision-anyres.png",
        "images/llava-onevision-modalities.png",
        "images/llava-onevision-data-1.png",
        "images/llava-onevision-data-2.png",
        "images/llava-onevision-training.png",
        "images/llava-onevision-transfer-s1.png",
        "images/llava-onevision-transfer-s2.png",
        "images/llava-onevision-transfer-s8.png",
    ],
    "module_04.html": [
        "images/qwen-vl-stages.png",
        "images/qwen-vl-stage1.png",
        "images/qwen-vl-stage2.png",
        "images/qwen-vl-examples.png",
        "images/qwen2-vl-architecture.png",
        "images/qwen2-vl-mrope.png",
        "images/qwen2-vl-capabilities.png",
    ],
    "module_05.html": [
        "images/qwen3-vl.png",
        "images/qwen3-vl-pretraining.png",
        "images/qwen3-vl-results.png",
    ],
    "module_06.html": [
        "images/chameleon.png",
        "images/chameleon-example.png",
        "images/vq-vae.png",
    ],
}

# Ground-truth factual anchor checks cross-checked against lecture_17.py, lecture_17.json & all 32 local figures
MODULE_FACT_CHECKS: dict[str, list[tuple[str, str]]] = {
    "module_01.html": [
        ("Omni model goal (understanding + generation, tokens)", r"(?:omni|全模态)[\s\S]*(?:理解|understanding)[\s\S]*(?:生成|generation)"),
        ("CLIP paper arXiv:2103.00020 & batch size 32,768", r"2103\.00020[\s\S]*32,?768|32,?768[\s\S]*2103\.00020"),
        ("CLIP data: 500K queries, 20K/query, 400M pairs & OpenCLIP/LAION-5B (2212.07143)", r"500\s*[Kk][\s\S]*400\s*[Mm][\s\S]*(?:OpenCLIP|LAION-5B)|2212\.07143"),
        ("Image preprocessing: bicubic shorter side 336 + CenterCrop(336)", r"bicubic[\s\S]*336|336[\s\S]*(?:center\s*crop|中心裁剪)"),
        ("Vision encoder: ViT-L/14@336px, 14x14 patches, Attention Pooling (2010.11929)", r"ViT-L/14@?336|14\s*[×x]\s*14[\s\S]*(?:Attention\s*Pooling|注意力池化)"),
        ("Text encoder: GPT-2 63M parameters, 12 layers, [EOS] activation", r"63\s*[Mm][\s\S]*12[\s\S]*(?:EOS|\[EOS\])"),
        ("Headline & ablation: zero-shot ImageNet vs 1.2M ResNet-50 & 4x/3x/12x efficiency", r"1\.2\s*[Mm][\s\S]*ResNet-50|4\s*[×xX][\s\S]*3\s*[×xX]"),
    ],
    "module_02.html": [
        ("SigLIP paper arXiv:2303.15343 & pairwise binary sigmoid loss", r"2303\.15343[\s\S]*(?:sigmoid|二分类|binary)"),
        ("Learnable temperature t and negative bias b (e.g., -10)", r"(?:偏置|bias)[\s\S]*(?:-10|负值|negative)"),
        ("WebLI dataset (2209.06794): O(billion), 100 languages, OCR, top 10%", r"2209\.06794[\s\S]*100|WebLI[\s\S]*100[\s\S]*10%"),
        ("Efficiency comparison: CLIP 10d x 256 TPUv3 vs SigLIP 5d x 32 TPUv4", r"256\s*TPU\s*v?3[\s\S]*32\s*TPU\s*v?4|32\s*TPU\s*v?4[\s\S]*256\s*TPU\s*v?3"),
        ("Per-chip vs total-pod FLOP/s clarification for L115", r"(?:275|123|8\.8|31\.5|单芯片|总算力|笔误|澄清)"),
        ("Batch size decoupling: better <16K, scales to 1M, 32K is enough", r"16\s*[Kk][\s\S]*32\s*[Kk]|1\s*[Mm][\s\S]*32\s*[Kk]"),
    ],
    "module_03.html": [
        ("LLaVA paper (2304.08485): CLIP + linear projection W + Vicuna", r"2304\.08485[\s\S]*Vicuna|Vicuna[\s\S]*(?:线性投影|linear\s*projection)"),
        ("LLaVA data: MS COCO + GPT-4 synthesis -> 158K examples", r"MS\s*COCO[\s\S]*GPT-4[\s\S]*158\s*[Kk]|158\s*[Kk]"),
        ("LLaVA 2-stage training (freeze Vision+LM -> freeze Vision, train W+LM)", r"(?:Stage|阶段)\s*1[\s\S]*(?:Stage|阶段)\s*2"),
        ("LLaVA-OneVision (2408.03326): SigLIP + 2-layer MLP + Qwen-2 72B", r"2408\.03326[\s\S]*Qwen[\s\-]*2[\s\-]*72B|Qwen[\s\-]*2[\s\-]*72B"),
        ("Higher-AnyRes & bilinear interpolation + 3 modalities token budget", r"AnyRes[\s\S]*(?:bilinear|双线性)"),
        ("Cross-modal zero-shot transfer (diagrams->multi-image, OCR->GUI agents, circle->video)", r"(?:GUI|界面)[\s\S]*(?:圆圈|circle|视觉提示|visual\s*prompt)"),
    ],
    "module_04.html": [
        ("Qwen-VL (2308.12966): OpenCLIP ViT-bigG (noting ViT-bigC typo) + 256 tokens + special tokens", r"2308\.12966[\s\S]*256[\s\S]*(?:&lt;img&gt;|&lt;box&gt;|ViT-bigG)"),
        ("Qwen-VL 3-stage training (freeze LM -> train all -> freeze vision)", r"(?:Stage|阶段)\s*1[\s\S]*(?:Stage|阶段)\s*2[\s\S]*(?:Stage|阶段)\s*3"),
        ("Qwen2-VL (2409.12191): 675M ViT initialized from DFN (2309.17425)", r"2409\.12191[\s\S]*675\s*[Mm][\s\S]*DFN|675\s*[Mm][\s\S]*2309\.17425"),
        ("Dynamic resolution exact math: 224x224 -> ViT/14 -> 2x2 merge -> 64 + 2 = 66 tokens", r"224[\s\S]*64[\s\S]*66"),
        ("Video sampling: 2 fps, max 16,384 tokens", r"2\s*(?:fps|帧/秒|frames/sec)[\s\S]*16,?384|16,?384"),
        ("M-RoPE (Multimodal Rotary Position Embedding) 3D axes (t, h, w)", r"(?:M-?RoPE|\\MRoPE)[\s\S]*(?:时间|temporal)[\s\S]*(?:高度|height)[\s\S]*(?:宽度|width)"),
    ],
    "module_05.html": [
        ("Qwen3-VL (2511.21631): Qwen-3 MoE up to 235B-A22B & 256K long context", r"2511\.21631[\s\S]*235B[\s\-]*A22B[\s\S]*256\s*[Kk]|235B[\s\-]*A22B[\s\S]*256\s*[Kk]"),
        ("SigLIP-2 vision encoder (2502.14786)", r"SigLIP[\s\-]*2[\s\S]*2502\.14786|2502\.14786"),
        ("Interleaved MRoPE: [t w h t w h ...] vs [t t t t w w w w h h h h]", r"(?:Interleaved|交错)[\s\S]*t\s*w\s*h|t\s*t\s*t\s*t[\s\S]*t\s*w\s*h"),
        ("Explicit video timestamps as text tokens", r"(?:时间戳|timestamp)"),
        ("Square-root-normalized per-token loss", r"(?:平方根|square[\s\-]*root|\\sqrt)"),
        ("DeepStack cross-layer visual injection (2406.04334)", r"DeepStack[\s\S]*2406\.04334|2406\.04334"),
        ("4-stage pre-training table (S0 67B/8K -> S1 1T/8K -> S2 1T/32K -> S3 100B/256K)", r"67\s*B[\s\S]*32,?768[\s\S]*262,?144|8\s*[Kk][\s\S]*32\s*[Kk][\s\S]*256\s*[Kk]"),
    ],
    "module_06.html": [
        ("Chameleon (2405.09818) early-fusion discrete tokens for understanding & generation", r"2405\.09818[\s\S]*(?:离散|discrete)"),
        ("VQ-VAE (1711.00937 & 2203.13131) + STE straight-through estimator", r"1711\.00937[\s\S]*(?:STE|直通|straight[\s\-]*through)|VQ-VAE[\s\S]*2203\.13131"),
        ("Chameleon image tokenizer: 512x512 -> 1024 tokens, 8192 codebook + new BPE", r"512[\s\S]*1,?024[\s\S]*8,?192"),
        ("2-stage training: Stage 1 (80%: 2.9T + 1.5T + 400B) & Stage 2 (20%: 50%/50%)", r"2\.9\s*T[\s\S]*1\.5\s*T[\s\S]*400\s*B"),
        ("Stability crisis: entropy mismatch, norm growth, logit drift -> QK-Norm & z-loss", r"(?:QK[\s\-]*Norm|\\QKNorm)[\s\S]*z[\s\-]*loss|z[\s\-]*loss[\s\S]*(?:QK[\s\-]*Norm|\\QKNorm)"),
        ("Lecture 17 grand summary: Continuous encoders + Transformer + diffusion models & 8-model synthesis", r"(?:diffusion|扩散)[\s\S]*(?:CLIP|SigLIP)[\s\S]*(?:Qwen3-VL|Chameleon)|CLIP[\s\S]*SigLIP[\s\S]*LLaVA[\s\S]*Qwen3-VL[\s\S]*Chameleon"),
    ],
}

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

FORBIDDEN_MATHJAX_CMDS = re.compile(
    r"\\(?:cancelto|cancel|bcancel|xcancel|enclose|bbox|require|color|textcolor|colorbox|fcolorbox|definecolor|boldsymbol|bm)\b"
)

# In MathJax v3 without textmacros active, \_ inside \text{...}/\texttt{...} renders a literal backslash!
TEXT_ESCAPED_UNDERSCORE = re.compile(
    r"\\(?:text|texttt|textrm|textbf|textit)\{[^{}]*\\_[^{}]*\}"
)

BASE_L17_MACROS = [
    "CLIP", "SigLIP", "ViT", "VLM", "LLM", "AnyRes", "MRoPE", "RoPE",
    "VQVAE", "QKNorm", "InfoNCE", "CE", "KL", "softmax", "sigmoid",
    "sg", "E", "Var", "FLOPs", "OCR", "BPE", "CoT",
]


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


def load_mathjs_macros(root: Path) -> list[str]:
    macros = list(BASE_L17_MACROS)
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
        r"\\(?:times|frac|sum|prod|sqrt|cdot|leq|geq|neq|approx|infty|text|texttt|mathrm|mathbf|"
        r"operatorname|mathbb|mathcal|alpha|beta|gamma|delta|sigma|theta|lambda|mu|pi|eta|psi|phi|tau|epsilon|varepsilon|Theta|Omega|"
        rf"rightarrow|leftarrow|to|succ|prec|nabla|log|exp|max|min|{macro_alt})\b)"
    )
    unrendered_pat = re.compile(
        r"(\\\(|\\\)|\\\[|\\\]|\$\$|"
        r"\\(?:frac|sum|prod|sqrt|operatorname|mathbb|mathcal|mathrm|mathbf|times|approx|leq|geq|infty|cdot|"
        rf"Theta|Omega|eta|alpha|beta|gamma|sigma|lambda|psi|phi|tau|theta|nabla|succ|prec|{macro_alt})\b)"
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
            "[l17-scaffold] style.css: uses descendant selector `.diagram-box svg` instead of direct-child `.diagram-box > svg` (breaks inline MathJax SVGs in .diagram-cap)"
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


def render_svg_montages(
    site_root: Path,
    filenames: list[str],
    screenshots_dir: Path,
    budget_ms: int,
    warnings: list[str],
) -> None:
    """Render all inline <svg> diagrams across audited files into clean montage PNGs for visual inspection."""
    svgs: list[tuple[str, int, str]] = []
    for fname in filenames:
        fpath = site_root / fname
        if not fpath.exists():
            continue
        txt = fpath.read_text(encoding="utf-8")
        for idx, sm in enumerate(re.finditer(r"<svg\b[\s\S]*?</svg>", txt), 1):
            svgs.append((fname, idx, sm.group(0)))

    if not svgs:
        return

    screenshots_dir.mkdir(parents=True, exist_ok=True)
    chunk_size = 6
    for c_idx in range(0, len(svgs), chunk_size):
        chunk = svgs[c_idx : c_idx + chunk_size]
        page_num = c_idx // chunk_size + 1
        cards_html = []
        for fname, idx, svg_code in chunk:
            cards_html.append(
                f'<div class="card"><div class="lbl">{fname} · SVG #{idx}</div>'
                f'<div class="svg-wrap">{svg_code}</div></div>'
            )
        html_doc = (
            "<!DOCTYPE html><html><head><meta charset='utf-8'>"
            "<style>"
            "body{margin:16px;background:#f4f5f7;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC',sans-serif;}"
            ".grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;}"
            ".card{background:#fff;border:1px solid #d1d5db;border-radius:10px;padding:12px;}"
            ".lbl{font-weight:700;font-size:14px;color:#1f2937;margin-bottom:8px;border-bottom:1px solid #eee;padding-bottom:4px;}"
            ".svg-wrap{display:flex;justify-content:center;align-items:center;overflow:hidden;}"
            ".svg-wrap > svg{width:100%;height:auto;max-height:460px;display:block;}"
            "</style></head><body><div class='grid'>"
            + "\n".join(cards_html)
            + "</div></body></html>"
        )
        montage_html = screenshots_dir / f"l17_svg_montage_{page_num}.html"
        montage_png = screenshots_dir / f"l17_svg_montage_{page_num}.png"
        montage_html.write_text(html_doc, encoding="utf-8")
        cmd = [
            str(CHROME_BIN),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--window-size=1600,1650",
            f"--virtual-time-budget={budget_ms}",
            f"--screenshot={montage_png}",
            f"file://{montage_html.resolve()}",
        ]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60)
        if proc.returncode != 0 or not montage_png.exists():
            warnings.append(f"SVG montage #{page_num} failed: rc={proc.returncode}")
        else:
            print(f"SVG_MONTAGE: {montage_png} ({montage_png.stat().st_size / 1024:.1f} KB, {len(chunk)} SVGs)")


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
                out_png = screenshots_dir / f"l17_{fname.replace('.html', '')}.png"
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

            render_svg_montages(site_root, filenames, screenshots_dir, budget_ms, warnings)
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
    svg_latex_pat: re.Pattern[str],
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
            if re.search(r"lecture_(?:0[1-9]|1[0-6])\.json", href):
                errors.append(
                    f'{tag} {fname}:{line_no}: stale non-L17 trace href "{href}" (expected lecture_17.json)'
                )
            if "lecture_17.json" in href:
                sm = re.search(r"[?&]step=(\d+)", href)
                if not sm:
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

    # 5. Check all src attributes, forbid external <img> / <script> & track local images referenced
    local_imgs_used: set[str] = set()
    for m in re.finditer(r"<(img|script|iframe|source)\b[^>]*\bsrc=\"([^\"]+)\"", text, re.IGNORECASE):
        elem = m.group(1).lower()
        src = m.group(2)
        line_no = offset_to_line(text, m.start())
        if not src.startswith(("http://", "https://", "data:")):
            resolved = (path.parent / unquote(src)).resolve()
            if not resolved.exists():
                errors.append(f'{tag} {fname}:{line_no}: broken <{elem}> src "{src}"')
            elif resolved.stat().st_size == 0:
                errors.append(f'{tag} {fname}:{line_no}: empty asset "{src}"')
            if elem == "img" and src.startswith("images/"):
                local_imgs_used.add(src)
        else:
            if elem == "img" and src.startswith(("http://", "https://")):
                errors.append(
                    f'{tag} {fname}:{line_no}: forbidden external <img> src "{src}" (L17 requires local images/*.png or inline SVG ONLY)'
                )
            elif src.startswith(("http://", "https://")):
                errors.append(
                    f'{tag} {fname}:{line_no}: external <{elem}> src "{src}" (offline site forbids external scripts/media)'
                )

    # 6. Inline <svg> XML well-formedness, zero LaTeX & zero stray $ inside <svg>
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
        if "$" in svg_str:
            errors.append(
                f"{tag} {fname}:{line_no}: SVG #{idx} contains '$' character (L17 strict hygiene: ZERO '$' in HTML/SVG)"
            )

    # 7. MathJax & strict prose hygiene checks
    masked_no_code = mask_blocks(text, ("script", "style", "pre", "code"))
    for fm in FORBIDDEN_MATHJAX_CMDS.finditer(masked_no_code):
        line_no = offset_to_line(masked_no_code, fm.start())
        errors.append(
            f'{tag} {fname}:{line_no}: forbidden offline-missing MathJax command "{fm.group(0)}"'
        )
    for tm in TEXT_ESCAPED_UNDERSCORE.finditer(masked_no_code):
        line_no = offset_to_line(masked_no_code, tm.start())
        errors.append(
            f'{tag} {fname}:{line_no}: escaped \\_ inside \\text/\\texttt renders literal backslash in MathJax v3: "{tm.group(0)}" (use \\mathrm{{a\\_b}} or <code>)'
        )

    prose_no_code = mask_blocks(text, ("script", "style", "pre", "code", "svg"))
    for bm in re.finditer(r"`[^`\n]{1,80}`", prose_no_code):
        line_no = offset_to_line(prose_no_code, bm.start())
        errors.append(
            f'{tag} {fname}:{line_no}: raw Markdown backticks in HTML prose: {bm.group(0)} (use <code>...</code>)'
        )

    body_clean = prose_no_code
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
            f"{tag} {fname}: found {ddollar} $$ delimiter(s) (L17 spec requires \\(...\\) and \\[...\\] ONLY)"
        )

    # Strict ZERO '$' anywhere in HTML prose (outside <script>/<style>/<pre>/<code>)
    no_tags = re.sub(r"<[^>]+>", lambda m: re.sub(r"[^\n]", " ", m.group(0)), body_clean)
    all_dollars: list[tuple[int, str]] = []
    for dm in re.finditer(r"\$", no_tags):
        ctx = no_tags[max(0, dm.start() - 12) : dm.end() + 18].strip().replace("\n", " ")
        all_dollars.append((offset_to_line(no_tags, dm.start()), ctx))
    if all_dollars:
        sample = [f"L{ln}:'{ctx}'" for ln, ctx in all_dollars[:6]]
        errors.append(
            f"{tag} {fname}: found {len(all_dollars)} stray '$' character(s) (L17 strict hygiene: ZERO '$' anywhere; use \\(...\\) for math and 'USD'/'美元' for currency): {sample}"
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
        elif size_kb < 65.0:
            warnings.append(f"{tag} {fname}: file size {size_kb:.1f} KB < 65 KB target")

        if cjk < 4500:
            errors.append(f"{tag} {fname}: CJK char count {cjk} < 4500")
        elif cjk < 6500:
            warnings.append(f"{tag} {fname}: CJK char count {cjk} < 6500 target")

        if h2s < 4:
            errors.append(f"{tag} {fname}: only {h2s} <h2> sections (< 4)")

        min_quizzes = 6 if fname == "module_06.html" else 5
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
        if cards < 1:
            errors.append(f"{tag} {fname}: no .paper-card found (>= 1 required per module)")
        if (open_inline + open_disp) == 0:
            errors.append(f"{tag} {fname}: no MathJax formulas found")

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

        for req_img in MODULE_REQUIRED_IMAGES.get(fname, []):
            if req_img not in local_imgs_used:
                errors.append(f'{tag} {fname}: missing required figure <img src="{req_img}">')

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
        "imgs": len(local_imgs_used),
        "quizzes": quizzes,
        "trace_steps": sorted(cited_steps),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CS336 Lecture 17 site_l17/")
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
        help="Optional directory to save screenshots + inline SVG montages during --browser",
    )
    parser.add_argument(
        "--shot-pages",
        nargs="+",
        default=ALL_HTML,
        help="Pages to screenshot when --screenshots is set (default: all 7 pages)",
    )
    parser.add_argument("--json", type=Path, default=None, help="Optional JSON report path")
    args = parser.parse_args()

    target_names = args.files if args.files else ALL_HTML
    full_audit = set(target_names) == set(ALL_HTML)

    errors: list[str] = []
    warnings: list[str] = []

    # 1. Core assets, CSS guard & copied images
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
                f"[l17-scaffold] MISSING {len(missing_imgs)}/{len(REQUIRED_IMAGES)} local images in site_l17/images/: {missing_imgs[:8]}"
            )

    macros = load_mathjs_macros(SITE_ROOT)
    svg_latex_pat, unrendered_pat = build_tex_patterns(macros)

    # 2. Load lecture_17.json trace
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
            "[l17-scaffold] math.js enables single-dollar inlineMath (L17 spec requires \\(...\\) only)"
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
            svg_latex_pat,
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
            unrendered_pat=unrendered_pat,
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
        f"MODULES: {mod_count}/6 | Total CJK={total_cjk:,} (avg {avg_cjk:,}/mod) | "
        f"SVGs={total_svgs} | Local Imgs={total_imgs}/{len(REQUIRED_IMAGES)} | Cards={total_cards} | Quizzes={total_quizzes} | "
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
