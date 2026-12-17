#!/usr/bin/env python3
"""Comprehensive static + headless Chrome QA validator for the π₁ Deep-Read Tutor site."""

from __future__ import annotations

import argparse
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
from urllib.parse import unquote, urlsplit

REPO_ROOT = Path('/Users/leopoldfitz/Documents/GitHub/lectures')
SITE_ROOT = REPO_ROOT / 'pi1_tutor' / 'site'
CHROME_BIN = Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

MODULE_FILES = [f'module_{i:02d}.html' for i in range(1, 13)]
ALL_HTML = ['index.html'] + MODULE_FILES
REQUIRED_ASSETS = ['style.css', 'math.js', 'vendor/tex-svg.js']

OWNER_MAP = {
    'index.html': 'site-architect',
    'style.css': 'site-architect',
    'math.js': 'site-architect',
    'vendor/tex-svg.js': 'site-architect',
    'module_01.html': 'author-part1',
    'module_02.html': 'author-part1',
    'module_03.html': 'author-arch',
    'module_04.html': 'author-arch',
    'module_05.html': 'author-rl-reason',
    'module_06.html': 'author-rl-reason',
    'module_07.html': 'author-eval',
    'module_08.html': 'author-eval',
    'module_09.html': 'author-transfer-vlm',
    'module_10.html': 'author-transfer-vlm',
    'module_11.html': 'author-ablation-future',
    'module_12.html': 'author-ablation-future',
}

CANONICAL_NAV_LINKS = [
    ('index.html', '⌂ 总览与路线'),
    ('module_01.html', '1 · 为什么需要动作原生预训练'),
    ('module_02.html', '2 · 具身基础模型的四条技术谱系'),
    ('module_03.html', '3 · MoT 总架构与从零视觉底座'),
    ('module_04.html', '4 · 动作与视频联合生成专家'),
    ('module_05.html', '5 · 预训练中的强化学习与价值专家'),
    ('module_06.html', '6 · 多层级具身推理与实时异步系统'),
    ('module_07.html', '7 · 物理任务视野（Horizon）评测科学'),
    ('module_08.html', '8 · 六大复杂长程任务与自主纠错'),
    ('module_09.html', '9 · 零样本跨本体迁移剖析'),
    ('module_10.html', '10 · 动作原生 VLM 与冻结 ViT 探针'),
    ('module_11.html', '11 · 控制变量消融与未披露项审计'),
    ('module_12.html', '12 · 全局综览与通往多小时自主'),
]

CANONICAL_NAV_GROUPS = [
    '第一部分 · 范式转向与历史脉络',
    '第二部分 · π₁ 统一架构深拆',
    '第三部分 · 评测科学与真机实验',
    '第四部分 · 表征验证、消融与未来',
]

EXPECTED_NAV_FOOTER = {
    'module_01.html': ['index.html', 'module_02.html'],
    'module_02.html': ['module_01.html', 'module_03.html'],
    'module_03.html': ['module_02.html', 'module_04.html'],
    'module_04.html': ['module_03.html', 'module_05.html'],
    'module_05.html': ['module_04.html', 'module_06.html'],
    'module_06.html': ['module_05.html', 'module_07.html'],
    'module_07.html': ['module_06.html', 'module_08.html'],
    'module_08.html': ['module_07.html', 'module_09.html'],
    'module_09.html': ['module_08.html', 'module_10.html'],
    'module_10.html': ['module_09.html', 'module_11.html'],
    'module_11.html': ['module_10.html', 'module_12.html'],
    'module_12.html': ['module_11.html', 'index.html'],
}

VOID_TAGS = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
    'link', 'meta', 'param', 'source', 'track', 'wbr',
}

# Offline tex-svg.js only bundles base + ams (autoload disabled in math.js)
FORBIDDEN_MATHJAX_CMDS = re.compile(
    r'\\(?:cancelto|cancel|bcancel|xcancel|enclose|bbox|require|'
    r'color|textcolor|colorbox|fcolorbox|definecolor|'
    r'bra|ket|braket|Bra|Ket|Braket|ketbra|Ketbra|set|Set|'
    r'xmapsto|xlongequal|xtofrom|xtwoheadrightarrow|xtwoheadleftarrow|'
    r'ce|pu|verb)\b'
)

SVG_LATEX_PATTERNS = re.compile(
    r'(\\\(|\\\)|\\\[|\\\]|\$\$|'
    r'\\(?:times|frac|sum|prod|sqrt|cdot|leq|geq|neq|approx|infty|text|mathrm|mathbf|'
    r'operatorname|mathbb|mathcal|alpha|beta|gamma|delta|sigma|theta|lambda|mu|pi|tau|'
    r'epsilon|rightarrow|leftarrow|to|in|ell)\b)'
)

UNRENDERED_TEX_PATTERN = re.compile(
    r'(\\\(|\\\)|\\\[|\\\]|\$\$|'
    r'\\(?:frac|sum|prod|sqrt|operatorname|mathbb|mathcal|mathrm|mathbf|times|approx|leq|geq|infty|cdot)\b)'
)

# Detect raw $...$ math (excluding currency like $100M, $5/hr, $2.5B)
CURRENCY_RE = re.compile(
    r'\$\d[\d,.]*(?:\s*(?:[kKmMbBtT]\b|million\b|billion\b|thousand\b|/\w+))'
    r'|\$\d[\d,.]*(?=\s*(?:[元美万亿，。；：、）\)]|$|to\b|and\b|or\b))'
)
RAW_DOLLAR_MATH_RE = re.compile(
    r'(?<!\$)\$(?!\$)([^$\n\u4e00-\u9fff]{1,70})(?<!\$)\$(?!\$)'
)
MATH_INTERIOR_HINT_RE = re.compile(
    r'(?:\\[A-Za-z]+|[_^{}]|[=<>≤≥≈∈]|^[A-Za-z][A-Za-z0-9\'\-\+\*/(), ]{0,24}$)'
)

QA_PROBE_SCRIPT = """<script data-qa-probe="1">
(function () {
  var errs = [];
  window.addEventListener('error', function (e) {
    errs.push('error:' + (e.message || e.type));
  });
  window.addEventListener('unhandledrejection', function (e) {
    errs.push('rejection:' + String(e.reason || 'unknown'));
  });
  var origErr = console.error;
  console.error = function () {
    errs.push('console.error:' + Array.prototype.slice.call(arguments).join(' '));
    return origErr.apply(console, arguments);
  };
  function report() {
    var doc = document.documentElement;
    var sw = doc.scrollWidth;
    var cw = doc.clientWidth;
    var offenders = [];
    if (sw > cw + 2) {
      document.querySelectorAll('body *').forEach(function (el) {
        if (offenders.length >= 5) return;
        var cs = window.getComputedStyle(el);
        if (cs.overflowX === 'auto' || cs.overflowX === 'scroll' || cs.overflowX === 'hidden') return;
        var r = el.getBoundingClientRect();
        if (r.right > cw + 4 && r.width > 0) {
          offenders.push((el.tagName || '').toLowerCase() + (el.className ? '.' + String(el.className).trim().split(/\\s+/).join('.') : '') + '(right=' + Math.round(r.right) + ')');
        }
      });
    }
    var m = document.createElement('meta');
    m.setAttribute('name', 'qa-metrics');
    m.setAttribute('content', JSON.stringify({
      scrollWidth: sw,
      clientWidth: cw,
      overflowX: sw > cw + 2,
      offenders: offenders,
      mjxCount: document.querySelectorAll('mjx-container').length,
      merrorCount: document.querySelectorAll('g[data-mml-node="merror"], mjx-merror').length,
      hasProgress: !!document.querySelector('.reading-progress'),
      hasQuizToggle: !!document.querySelector('[data-quiz-toggle="all"]'),
      jsErrors: errs
    }));
    document.head.appendChild(m);
  }
  window.addEventListener('load', function () {
    var p = (window.MathJax && window.MathJax.startup && window.MathJax.startup.promise)
      ? window.MathJax.startup.promise
      : Promise.resolve();
    p.then(function () { setTimeout(report, 150); }, function (e) {
      errs.push('mathjax-promise:' + String(e));
      setTimeout(report, 150);
    });
  });
})();
</script>"""


def owner_tag(name: str) -> str:
    return f'[@{OWNER_MAP.get(name, "unknown")}]'


def offset_to_line(text: str, pos: int) -> int:
    return text.count('\n', 0, pos) + 1


def mask_blocks(text: str, tags: tuple[str, ...]) -> str:
    """Replace matched HTML blocks with same-line-count spaces to preserve line numbers."""
    pat = re.compile(r'<(' + '|'.join(tags) + r')\b[\s\S]*?</\1>', re.IGNORECASE)
    return pat.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), text)


def mask_no_mathjax_divs(html_str: str) -> str:
    """Strip elements carrying class='...no-mathjax...' for unrendered-TeX checking."""
    # Handles .formula-quote / .formula-code / .formula-tree blocks cleanly
    return re.sub(
        r'<([a-zA-Z0-9]+)\b[^>]*\bclass="[^"]*\bno-mathjax\b[^"]*"[^>]*>[\s\S]*?</\1>',
        ' ',
        html_str,
    )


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
        if tag in ('script', 'style', 'svg'):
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
            self.errors.append(f'line {line}: unexpected closing </{tag}>')
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            for idx in range(len(self.stack) - 1, -1, -1):
                if self.stack[idx][0] == tag:
                    unclosed = self.stack[idx + 1:]
                    self.errors.append(f'line {line}: </{tag}> closed while {unclosed} still open')
                    del self.stack[idx:]
                    return
            self.errors.append(
                f'line {line}: mismatched </{tag}> (top of stack is <{self.stack[-1][0]}> from line {self.stack[-1][1]})'
            )

    def finish(self) -> list[str]:
        if self.skip_tag:
            self.errors.append(f'unclosed <{self.skip_tag}> block')
        for tag, line in self.stack:
            self.errors.append(f'line {line}: unclosed <{tag}>')
        return self.errors


class QuizDetailsCounter(HTMLParser):
    """Count direct/nested <details> inside .quiz containers."""

    def __init__(self) -> None:
        super().__init__()
        self.quiz_div_depths: list[int] = []
        self.div_depth = 0
        self.has_quiz_div = False
        self.quiz_details = 0
        self.total_details = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t == 'div':
            self.div_depth += 1
            cls = dict(attrs).get('class') or ''
            if re.search(r'\bquiz\b', cls):
                self.has_quiz_div = True
                self.quiz_div_depths.append(self.div_depth)
        elif t == 'details':
            self.total_details += 1
            if self.quiz_div_depths:
                self.quiz_details += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == 'div':
            if self.quiz_div_depths and self.quiz_div_depths[-1] == self.div_depth:
                self.quiz_div_depths.pop()
            self.div_depth = max(0, self.div_depth - 1)


def count_quizzes(html_fragment: str) -> tuple[int, int]:
    parser = QuizDetailsCounter()
    parser.feed(html_fragment)
    if parser.has_quiz_div:
        return parser.quiz_details, parser.total_details
    return 0, parser.total_details


def strip_tags(s: str) -> str:
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def extract_div_by_class(html_str: str, cls_name: str) -> str | None:
    """Return inner HTML of the first <div class='...cls_name...'>, respecting nested <div> tags."""
    m = re.search(rf'<div\b[^>]*\bclass="[^"]*\b{re.escape(cls_name)}\b[^"]*"[^>]*>', html_str, re.IGNORECASE)
    if not m:
        return None
    start = m.end()
    depth = 1
    for tm in re.finditer(r'<(/?)div\b[^>]*>', html_str[start:], re.IGNORECASE):
        if tm.group(1) == '/':
            depth -= 1
            if depth == 0:
                return html_str[start:start + tm.start()]
        else:
            depth += 1
    return None


class QATrackingHandler(http.server.SimpleHTTPRequestHandler):
    http_errors: list[tuple[str, int]] = []
    inject_probe: bool = True

    def log_message(self, format: str, *args) -> None:
        return

    def do_GET(self) -> None:
        parsed = urlsplit(self.path)
        if self.__class__.inject_probe and parsed.path.endswith('.html'):
            fs_path = Path(self.translate_path(parsed.path))
            if fs_path.is_file():
                html = fs_path.read_text(encoding='utf-8')
                if '</body>' in html:
                    html = html.replace('</body>', QA_PROBE_SCRIPT + '\n</body>', 1)
                else:
                    html += QA_PROBE_SCRIPT
                payload = html.encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
                return
        super().do_GET()

    def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
        if self.path != '/favicon.ico':
            self.__class__.http_errors.append((self.path, code))
        super().send_error(code, message, explain)


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def start_local_server(root: Path, inject_probe: bool = True) -> tuple[ThreadingHTTPServer, int]:
    QATrackingHandler.http_errors = []
    QATrackingHandler.inject_probe = inject_probe
    handler = functools.partial(QATrackingHandler, directory=str(root))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def run_browser_checks(
    site_root: Path,
    target_files: list[str],
    budget_ms: int,
    viewport: str,
    screenshots_dir: Path | None,
    shot_pages: list[str],
) -> tuple[dict[str, dict], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    results: dict[str, dict] = {}

    if not CHROME_BIN.exists():
        errors.append(f'Chrome binary not found at {CHROME_BIN}')
        return results, errors, warnings

    server, port = start_local_server(site_root, inject_probe=True)
    try:
        for fname in target_files:
            if not (site_root / fname).exists():
                continue
            QATrackingHandler.http_errors.clear()
            url = f'http://127.0.0.1:{port}/{fname}'
            cmd = [
                str(CHROME_BIN),
                '--headless=new',
                '--disable-gpu',
                '--no-sandbox',
                f'--window-size={viewport}',
                f'--virtual-time-budget={budget_ms}',
                '--dump-dom',
                url,
            ]
            proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60)
            dom = proc.stdout
            http_errs = list(QATrackingHandler.http_errors)

            # Parse injected qa-metrics meta
            metrics = {}
            mm = re.search(r'<meta\s+name="qa-metrics"\s+content="([^"]+)"', dom)
            if mm:
                raw_json = mm.group(1).replace('&quot;', '"').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
                try:
                    metrics = json.loads(raw_json)
                except json.JSONDecodeError:
                    metrics = {}

            mjx_count = metrics.get('mjxCount', len(re.findall(r'<mjx-container\b', dom)))
            merror_count = metrics.get(
                'merrorCount',
                len(re.findall(r'<g[^>]*data-mml-node="merror"[^>]*>|<mjx-merror\b[^>]*>', dom)),
            )
            js_errs = metrics.get('jsErrors', [])
            overflow_x = metrics.get('overflowX', False)
            offenders = metrics.get('offenders', [])

            # Check unrendered TeX in rendered DOM outside code/pre/script/style/svg/mjx-container/.no-mathjax
            dom_clean = mask_blocks(dom, ('script', 'style', 'pre', 'code', 'svg', 'mjx-container'))
            dom_clean = mask_no_mathjax_divs(dom_clean)
            dom_text = re.sub(r'<[^>]+>', ' ', dom_clean)
            unrendered = [m.group(0) for m in UNRENDERED_TEX_PATTERN.finditer(dom_text)]

            results[fname] = {
                'mjx_containers': mjx_count,
                'merror_count': merror_count,
                'unrendered_tex': len(unrendered),
                'js_errors': len(js_errs),
                'http_errors': len(http_errs),
                'overflow_x': overflow_x,
                'scroll_w': metrics.get('scrollWidth'),
                'client_w': metrics.get('clientWidth'),
            }

            if proc.returncode != 0:
                errors.append(f'{owner_tag(fname)} {fname}: Chrome exited with code {proc.returncode}')
            if http_errs:
                errors.append(f'{owner_tag(fname)} {fname}: HTTP 4xx/5xx errors: {http_errs}')
            if js_errs:
                errors.append(f'{owner_tag(fname)} {fname}: JS/console errors ({len(js_errs)}): {js_errs[:3]}')
            if merror_count > 0:
                errors.append(f'{owner_tag(fname)} {fname}: {merror_count} mjx-merror element(s) in rendered DOM')
            if unrendered:
                errors.append(f'{owner_tag(fname)} {fname}: {len(unrendered)} unrendered TeX token(s): {unrendered[:5]}')
            if fname != 'index.html' and mjx_count == 0:
                errors.append(f'{owner_tag(fname)} {fname}: 0 <mjx-container> rendered (MathJax failed?)')
            if overflow_x:
                errors.append(
                    f'{owner_tag(fname)} {fname}: horizontal page overflow '
                    f'(scrollWidth={metrics.get("scrollWidth")} > clientWidth={metrics.get("clientWidth")}; {offenders})'
                )

        if screenshots_dir is not None:
            QATrackingHandler.inject_probe = False
            screenshots_dir.mkdir(parents=True, exist_ok=True)
            for fname in shot_pages:
                if not (site_root / fname).exists():
                    continue
                url = f'http://127.0.0.1:{port}/{fname}'
                stem = fname.replace('.html', '')
                out_png = screenshots_dir / f'pi1_{stem}.png'
                cmd = [
                    str(CHROME_BIN),
                    '--headless=new',
                    '--disable-gpu',
                    '--no-sandbox',
                    f'--window-size={viewport}',
                    f'--virtual-time-budget={budget_ms}',
                    f'--screenshot={out_png}',
                    url,
                ]
                proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60)
                if proc.returncode != 0 or not out_png.exists():
                    warnings.append(f'Screenshot failed for {fname}: rc={proc.returncode}')
                else:
                    print(f'SCREENSHOT: {out_png} ({out_png.stat().st_size / 1024:.1f} KB)')
    finally:
        server.shutdown()
        server.server_close()

    return results, errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description='Validate π₁ Deep-Read Tutor site (pi1_tutor/site/).')
    parser.add_argument('files', nargs='*', help='Optional subset of HTML filenames to check (default: all 13)')
    parser.add_argument('--browser', action='store_true', help='Run headless Chrome MathJax, console & layout checks')
    parser.add_argument('--screenshots', type=Path, default=None, help='Directory to save PNG screenshots')
    parser.add_argument(
        '--shot-pages',
        nargs='+',
        default=['index.html', 'module_03.html', 'module_07.html', 'module_11.html'],
        help='Pages to screenshot when --screenshots is set',
    )
    parser.add_argument('--viewport', default='1440,900', help='Chrome viewport W,H (default: 1440,900)')
    parser.add_argument('--budget', type=int, default=10000, help='Chrome virtual-time-budget in ms')
    parser.add_argument('--json', type=Path, default=None, help='Optional path to write JSON report')
    args = parser.parse_args()

    target_files = args.files if args.files else ALL_HTML
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Core assets
    for asset in REQUIRED_ASSETS:
        p = SITE_ROOT / asset
        if not p.exists():
            errors.append(f'{owner_tag(asset)} MISSING asset {asset}')
        elif p.stat().st_size == 0:
            errors.append(f'{owner_tag(asset)} EMPTY asset {asset}')

    # 2. Preload IDs across all existing HTML files (for cross-file anchor checks)
    file_ids: dict[str, set[str]] = {}
    file_texts: dict[str, str] = {}
    for fname in ALL_HTML:
        p = SITE_ROOT / fname
        if not p.exists():
            if fname in target_files:
                errors.append(f'{owner_tag(fname)} MISSING {fname}')
            continue
        text = p.read_text(encoding='utf-8')
        file_texts[fname] = text
        id_lines: dict[str, list[int]] = {}
        for m in re.finditer(r'\bid="([^"]+)"', text):
            id_lines.setdefault(m.group(1), []).append(offset_to_line(text, m.start()))
        file_ids[fname] = set(id_lines.keys())
        if fname in target_files:
            for id_val, lines in sorted(id_lines.items()):
                if len(lines) > 1:
                    errors.append(f'{owner_tag(fname)} {fname}: duplicate id="{id_val}" at lines {lines}')

    module_stats: dict[str, dict] = {}
    total_cjk = 0
    total_svgs = 0
    total_cards = 0
    total_quizzes = 0

    for fname in target_files:
        if fname not in file_texts:
            continue
        p = SITE_ROOT / fname
        text = file_texts[fname]

        # Head essentials
        if '<!DOCTYPE html>' not in text[:200] and '<!doctype html>' not in text[:200]:
            errors.append(f'{owner_tag(fname)} {fname}: missing <!DOCTYPE html>')
        if 'name="viewport"' not in text:
            errors.append(f'{owner_tag(fname)} {fname}: missing meta[name="viewport"]')
        for asset in REQUIRED_ASSETS:
            if asset not in text:
                errors.append(f'{owner_tag(fname)} {fname}: missing reference to {asset}')

        # HTML tag balance
        checker = TagBalanceChecker()
        checker.feed(text)
        tag_errs = checker.finish()
        for te in tag_errs[:5]:
            errors.append(f'{owner_tag(fname)} {fname}: HTML tag error: {te}')
        if len(tag_errs) > 5:
            errors.append(f'{owner_tag(fname)} {fname}: ... and {len(tag_errs) - 5} more HTML tag errors')

        # Canonical sidebar check
        aside_m = re.search(r'<aside\s+class="sidebar"[^>]*>([\s\S]*?)</aside>', text)
        if not aside_m:
            errors.append(f'{owner_tag(fname)} {fname}: missing <aside class="sidebar">')
        else:
            aside_html = aside_m.group(1)
            nav_m = re.search(r'<nav[^>]*>([\s\S]*?)</nav>', aside_html)
            if not nav_m:
                errors.append(f'{owner_tag(fname)} {fname}: missing <nav> in sidebar')
            else:
                nav_html = nav_m.group(1)
                nav_links = [
                    (m.group(1), strip_tags(m.group(2)))
                    for m in re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>', nav_html)
                ]
                if nav_links != CANONICAL_NAV_LINKS:
                    errors.append(
                        f'{owner_tag(fname)} {fname}: sidebar <nav> links/labels do not match locked curriculum_lock.md '
                        f'(got {len(nav_links)} links, expected {len(CANONICAL_NAV_LINKS)})'
                    )
                nav_groups = [
                    strip_tags(m.group(1))
                    for m in re.finditer(r'<div\s+class="nav-group"[^>]*>([\s\S]*?)</div>', nav_html)
                ]
                if nav_groups != CANONICAL_NAV_GROUPS:
                    errors.append(f'{owner_tag(fname)} {fname}: sidebar .nav-group mismatch: {nav_groups}')

            active_links = re.findall(
                r'<a\s+[^>]*href="([^"]+)"[^>]*class="[^"]*\bactive\b[^"]*"|'
                r'<a\s+[^>]*class="[^"]*\bactive\b[^"]*"[^>]*href="([^"]+)"',
                aside_html,
            )
            active_hrefs = [a or b for a, b in active_links]
            if active_hrefs != [fname]:
                errors.append(
                    f'{owner_tag(fname)} {fname}: sidebar active link mismatch: {active_hrefs} (expected {[fname]})'
                )
            if 'π₁ · Tutor' not in aside_html or 'https://www.pi.website/blog/pi1' not in aside_html or 'https://www.pi.website/download/pi1.pdf' not in aside_html:
                errors.append(
                    f'{owner_tag(fname)} {fname}: sidebar .brand or .foot missing canonical π₁ brand / blog / PDF links'
                )

        # Links & anchors check
        for m in re.finditer(r'href="([^"]+)"', text):
            href = m.group(1)
            line_no = offset_to_line(text, m.start())
            if href == '#':
                errors.append(f'{owner_tag(fname)} {fname}:{line_no}: placeholder href="#"')
                continue
            if href.startswith(('http://', 'https://', 'mailto:', 'javascript:', 'data:')):
                continue
            base, _sep, frag = href.partition('#')
            target = (p.parent / unquote(base)).resolve() if base else p.resolve()
            if base and not target.exists():
                # Allow missing sibling module only when validating a partial subset
                if args.files and target.name in ALL_HTML and target.name not in target_files:
                    warnings.append(f'{owner_tag(fname)} {fname}:{line_no}: sibling module not yet written: {href}')
                else:
                    errors.append(f'{owner_tag(fname)} {fname}:{line_no}: broken href "{href}"')
            if frag and target.suffix == '.html' and target.parent == SITE_ROOT.resolve() and target.name in file_ids:
                if frag not in file_ids[target.name]:
                    errors.append(
                        f'{owner_tag(fname)} {fname}:{line_no}: broken anchor "{href}" (id "{frag}" not in {target.name})'
                    )

        # src attributes check
        for m in re.finditer(r'\bsrc="([^"]+)"', text):
            src = m.group(1)
            line_no = offset_to_line(text, m.start())
            if not src.startswith(('http://', 'https://', 'data:')):
                if not (p.parent / unquote(src)).exists():
                    errors.append(f'{owner_tag(fname)} {fname}:{line_no}: broken src "{src}"')

        # Inline SVG XML well-formedness, viewBox, defs IDs, and ban on LaTeX inside <svg>
        svg_matches = list(re.finditer(r'<svg\b[\s\S]*?</svg>', text))
        defs_ids_seen: dict[str, int] = {}
        for idx, sm in enumerate(svg_matches, 1):
            svg_str = sm.group(0)
            line_no = offset_to_line(text, sm.start())
            if 'viewBox=' not in svg_str:
                errors.append(f'{owner_tag(fname)} {fname}:{line_no}: SVG #{idx} missing viewBox')
            try:
                root_el = ET.fromstring(svg_str)
                for defs_el in root_el.iter():
                    if defs_el.tag.endswith('defs'):
                        for child in defs_el.iter():
                            cid = child.attrib.get('id')
                            if cid:
                                if cid in defs_ids_seen:
                                    errors.append(
                                        f'{owner_tag(fname)} {fname}:{line_no}: duplicate SVG <defs> id="{cid}" '
                                        f'(also in SVG #{defs_ids_seen[cid]})'
                                    )
                                defs_ids_seen[cid] = idx
            except ET.ParseError as e:
                errors.append(f'{owner_tag(fname)} {fname}:{line_no}: SVG #{idx} XML parse error: {e}')
            latex_hits = [lm.group(0) for lm in SVG_LATEX_PATTERNS.finditer(svg_str)]
            if latex_hits:
                errors.append(
                    f'{owner_tag(fname)} {fname}:{line_no}: SVG #{idx} contains forbidden LaTeX {latex_hits[:5]}'
                )

        # MathJax static checks (outside script/style/pre/code/svg)
        body_clean = mask_blocks(text, ('script', 'style', 'pre', 'code', 'svg'))
        for fm in FORBIDDEN_MATHJAX_CMDS.finditer(body_clean):
            line_no = offset_to_line(body_clean, fm.start())
            errors.append(
                f'{owner_tag(fname)} {fname}:{line_no}: forbidden offline-missing MathJax command "{fm.group(0)}"'
            )

        open_inline = len(re.findall(r'\\\(', body_clean))
        close_inline = len(re.findall(r'\\\)', body_clean))
        open_disp = len(re.findall(r'\\\[', body_clean))
        close_disp = len(re.findall(r'\\\]', body_clean))
        ddollar = len(re.findall(r'\$\$', body_clean))
        if open_inline != close_inline:
            errors.append(f'{owner_tag(fname)} {fname}: unbalanced \\( ({open_inline}) vs \\) ({close_inline})')
        if open_disp != close_disp:
            errors.append(f'{owner_tag(fname)} {fname}: unbalanced \\[ ({open_disp}) vs \\] ({close_disp})')
        if ddollar % 2 != 0:
            errors.append(f'{owner_tag(fname)} {fname}: unbalanced $$ ({ddollar})')

        # Raw $...$ math detection (allowing currency like $100M, $5/hr)
        no_dd = re.sub(r'\$\$[\s\S]*?\$\$', lambda m: re.sub(r'[^\n]', ' ', m.group(0)), body_clean)
        no_tags = re.sub(r'<[^>]+>', lambda m: re.sub(r'[^\n]', ' ', m.group(0)), no_dd)
        no_currency = CURRENCY_RE.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), no_tags)
        for dm in RAW_DOLLAR_MATH_RE.finditer(no_currency):
            inner = dm.group(1).strip()
            if inner and MATH_INTERIOR_HINT_RE.search(inner):
                line_no = offset_to_line(no_currency, dm.start())
                errors.append(
                    f'{owner_tag(fname)} {fname}:{line_no}: unescaped raw $...$ math "${inner}$" (use \\(...\\))'
                )

        # Module-specific checks
        if fname != 'index.html':
            nf_html = extract_div_by_class(text, 'nav-footer')
            if nf_html is None:
                errors.append(f'{owner_tag(fname)} {fname}: missing .nav-footer')
            else:
                nf_hrefs = re.findall(r'href="([^"]+)"', nf_html)
                if nf_hrefs != EXPECTED_NAV_FOOTER[fname]:
                    errors.append(
                        f'{owner_tag(fname)} {fname}: .nav-footer mismatch {nf_hrefs} != {EXPECTED_NAV_FOOTER[fname]}'
                    )

            main_m = re.search(r'<main[^>]*>([\s\S]*?)</main>', text)
            main_html = main_m.group(1) if main_m else text
            main_no_svg = mask_blocks(main_html, ('script', 'style', 'svg'))
            main_text = re.sub(r'<[^>]+>', ' ', main_no_svg)
            cjk = len(re.findall(r'[\u4e00-\u9fff]', main_text))
            size_kb = round(p.stat().st_size / 1024, 1)

            # H2 vs .page-toc anchor matching
            h2_matches = list(re.finditer(r'<h2\b([^>]*)>', main_html))
            h2_ids: list[str] = []
            for h2m in h2_matches:
                idm = re.search(r'\bid="([^"]+)"', h2m.group(1))
                if not idm:
                    errors.append(f'{owner_tag(fname)} {fname}: <h2> missing id attribute')
                else:
                    h2_ids.append(idm.group(1))

            toc_html = extract_div_by_class(main_html, 'page-toc')
            if toc_html is None:
                errors.append(f'{owner_tag(fname)} {fname}: missing .page-toc')
            else:
                toc_anchors = re.findall(r'href="#([^"]+)"', toc_html)
                missing_from_toc = [hid for hid in h2_ids if hid not in toc_anchors]
                if missing_from_toc:
                    errors.append(
                        f'{owner_tag(fname)} {fname}: <h2> id(s) missing from .page-toc: {missing_from_toc}'
                    )

            quizzes, all_details = count_quizzes(main_html)
            cards = len(re.findall(r'class="[^"]*\bpaper-card\b[^"]*"', main_html))
            steps_lines = len(re.findall(r'class="[^"]*\bsteps-line\b[^"]*"', main_html))
            has_recap_id = 'id="sec-recap"' in main_html
            has_formula_tree = bool(re.search(r'class="[^"]*\bformula-tree\b[^"]*"', main_html))
            svg_count = len(svg_matches)

            total_cjk += cjk
            total_svgs += svg_count
            total_cards += cards
            total_quizzes += quizzes

            if cjk < 4500:
                errors.append(f'{owner_tag(fname)} {fname}: CJK count {cjk} < 4500 hard floor')
            elif cjk < 5200:
                warnings.append(f'{owner_tag(fname)} {fname}: CJK count {cjk} < 5200 (target 5500-8500)')
            if size_kb < 28.0:
                errors.append(f'{owner_tag(fname)} {fname}: file size {size_kb:.1f} KB < 28 KB hard floor')
            elif size_kb < 35.0:
                warnings.append(f'{owner_tag(fname)} {fname}: file size {size_kb:.1f} KB < 35 KB target')
            if len(h2_matches) < 5:
                errors.append(f'{owner_tag(fname)} {fname}: <h2> count {len(h2_matches)} < 5')
            if quizzes != 5:
                errors.append(
                    f'{owner_tag(fname)} {fname}: .quiz <details> count {quizzes} != 5 (total <details>={all_details})'
                )
            if svg_count < 1:
                errors.append(f'{owner_tag(fname)} {fname}: inline <svg> count {svg_count} < 1')
            elif svg_count < 2:
                warnings.append(f'{owner_tag(fname)} {fname}: inline <svg> count {svg_count} < 2 recommended')
            if not has_recap_id or not has_formula_tree:
                errors.append(
                    f'{owner_tag(fname)} {fname}: missing recap requirements (id="sec-recap"={has_recap_id}, .formula-tree={has_formula_tree})'
                )
            if cards < 1:
                errors.append(f'{owner_tag(fname)} {fname}: .paper-card count {cards} < 1')
            if steps_lines < 3:
                errors.append(f'{owner_tag(fname)} {fname}: .steps-line count {steps_lines} < 3')

            module_stats[fname] = {
                'size_kb': size_kb,
                'cjk': cjk,
                'h2': len(h2_matches),
                'svgs': svg_count,
                'cards': cards,
                'quizzes': quizzes,
                'steps': steps_lines,
            }
        else:
            main_m = re.search(r'<main[^>]*>([\s\S]*?)</main>', text)
            main_html = main_m.group(1) if main_m else text
            main_text = re.sub(r'<[^>]+>', ' ', mask_blocks(main_html, ('script', 'style', 'svg')))
            module_stats[fname] = {
                'size_kb': round(p.stat().st_size / 1024, 1),
                'cjk': len(re.findall(r'[\u4e00-\u9fff]', main_text)),
                'h2': len(re.findall(r'<h2\b', main_html)),
                'svgs': len(svg_matches),
                'cards': len(re.findall(r'class="[^"]*\bpaper-card\b[^"]*"', main_html)),
                'quizzes': 0,
                'steps': len(re.findall(r'class="[^"]*\bsteps-line\b[^"]*"', main_html)),
            }

    # 3. Optional headless Chrome checks
    chrome_results: dict[str, dict] = {}
    if args.browser:
        c_res, c_errs, c_warns = run_browser_checks(
            SITE_ROOT,
            target_files=target_files,
            budget_ms=args.budget,
            viewport=args.viewport,
            screenshots_dir=args.screenshots,
            shot_pages=args.shot_pages,
        )
        chrome_results = c_res
        errors.extend(c_errs)
        warnings.extend(c_warns)

    # 4. Summary report
    print('=' * 124)
    print(
        f'{"File":15s} | {"KB":>5s} | {"CJK":>5s} | {"H2":>2s} | {"SVG":>3s} | '
        f'{"Card":>4s} | {"Quiz":>4s} | {"Src":>3s} | {"MJX":>4s} | {"MErr":>4s} | '
        f'{"UnTex":>5s} | {"JSErr":>5s} | {"OvfX":>4s}'
    )
    print('-' * 124)
    for fname in target_files:
        st = module_stats.get(fname)
        if not st:
            print(f'{fname:15s} | MISSING')
            continue
        cr = chrome_results.get(fname, {})
        mjx_s = str(cr['mjx_containers']) if 'mjx_containers' in cr else '-'
        merr_s = str(cr['merror_count']) if 'merror_count' in cr else '-'
        utex_s = str(cr['unrendered_tex']) if 'unrendered_tex' in cr else '-'
        jerr_s = str(cr['js_errors']) if 'js_errors' in cr else '-'
        ovf_s = ('YES' if cr['overflow_x'] else 'no') if 'overflow_x' in cr else '-'
        print(
            f'{fname:15s} | {st["size_kb"]:5.1f} | {st["cjk"]:5d} | {st["h2"]:2d} | {st["svgs"]:3d} | '
            f'{st["cards"]:4d} | {st["quizzes"]:4d} | {st["steps"]:3d} | {mjx_s:>4s} | {merr_s:>4s} | '
            f'{utex_s:>5s} | {jerr_s:>5s} | {ovf_s:>4s}'
        )
    print('=' * 124)
    mod_count = sum(1 for f in target_files if f != 'index.html' and f in module_stats)
    avg_cjk = total_cjk // mod_count if mod_count else 0
    total_mjx = sum(v.get('mjx_containers', 0) for v in chrome_results.values())
    print(
        f'MODULES: {mod_count}/12 | Total CJK={total_cjk:,} (avg {avg_cjk:,}/mod) | '
        f'SVGs={total_svgs} | Cards={total_cards} | Quizzes={total_quizzes} | Rendered MJX={total_mjx}'
    )
    print('-' * 124)
    for w in warnings:
        print('WARNING:', w)
    for e in errors:
        print('ERROR:  ', e)
    print(f'RESULT: {len(errors)} errors, {len(warnings)} warnings')

    if args.json is not None:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(
            json.dumps(
                {
                    'modules': module_stats,
                    'chrome': chrome_results,
                    'errors': errors,
                    'warnings': warnings,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding='utf-8',
        )

    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
