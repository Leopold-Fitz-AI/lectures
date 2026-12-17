#!/usr/bin/env python3
"""Comprehensive static + headless Chrome MathJax QA validator for CS336 Lecture 6 site."""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import re
import socketserver
import subprocess
import sys
import threading
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path('/Users/leopoldfitz/Documents/GitHub/lectures')
SITE_ROOT = REPO_ROOT / 'cs336_tutor' / 'site_l6'
CHROME_BIN = Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

HTML_FILES = ['index.html'] + [f'module_{i:02d}.html' for i in range(1, 11)]
REQUIRED_ASSETS = ['style.css', 'math.js', 'vendor/tex-svg.js']

OWNER_MAP = {
    'index.html': 'l6-part1',
    'style.css': 'l6-part1',
    'math.js': 'l6-part1',
    'vendor/tex-svg.js': 'l6-part1',
    'module_01.html': 'l6-part1',
    'module_02.html': 'l6-part1',
    'module_03.html': 'l6-part2',
    'module_04.html': 'l6-part2',
    'module_05.html': 'l6-part2',
    'module_06.html': 'l6-part3',
    'module_07.html': 'l6-part3',
    'module_08.html': 'l6-part3',
    'module_09.html': 'l6-part4',
    'module_10.html': 'l6-part4',
}

EXPECTED_NAV = {
    'module_01.html': ['index.html', 'module_02.html'],
    'module_02.html': ['module_01.html', 'module_03.html'],
    'module_03.html': ['module_02.html', 'module_04.html'],
    'module_04.html': ['module_03.html', 'module_05.html'],
    'module_05.html': ['module_04.html', 'module_06.html'],
    'module_06.html': ['module_05.html', 'module_07.html'],
    'module_07.html': ['module_06.html', 'module_08.html'],
    'module_08.html': ['module_07.html', 'module_09.html'],
    'module_09.html': ['module_08.html', 'module_10.html'],
    'module_10.html': ['module_09.html', 'index.html'],
}

EXPECTED_MODULE_STAGES = {
    'module_01.html': (1, 42),
    'module_02.html': (43, 90),
    'module_03.html': (91, 161),
    'module_04.html': (162, 216),
    'module_05.html': (217, 257),
    'module_06.html': (258, 285),
    'module_07.html': (286, 293),
    'module_08.html': (294, 337),
    'module_09.html': (338, 361),
    'module_10.html': (362, 442),
}

FOUR_STAGES = [
    ('Stage 1 (Hardware & Microarch)', 1, 90),
    ('Stage 2 (Benchmark, Profiler & GeLU)', 91, 257),
    ('Stage 3 (Triton, PTX & Reductions)', 258, 361),
    ('Stage 4 (Tiled Matmul+ReLU & Recap)', 362, 442),
]

FORBIDDEN_MATHJAX_CMDS = re.compile(
    r'\\(?:cancelto|cancel|bcancel|xcancel|enclose|bbox|require)\b'
)

SVG_LATEX_PATTERNS = re.compile(
    r'(\\\(|\\\)|\\\[|\\\]|\$\$|'
    r'\\(?:times|frac|sum|prod|sqrt|cdot|leq|geq|neq|approx|infty|text|mathrm|mathbf|operatorname|mathbb|alpha|beta|gamma|delta|sigma|theta|lambda|mu|pi|rightarrow|leftarrow|to)\b)'
)

UNRENDERED_TEX_PATTERN = re.compile(
    r'(\\\(|\\\)|\\\[|\\\]|\$\$|'
    r'\\(?:frac|sum|prod|sqrt|operatorname|mathbb|mathrm|mathbf|times|approx|leq|geq|infty|cdot)\b)'
)

SUSPICIOUS_DOLLAR_TEX = re.compile(r'(?<!\$)\$(?!\$)([^$\n]{1,60}(?:\\|_|\^)[^$\n]{0,60})(?<!\$)\$(?!\$)')


def owner_tag(name: str) -> str:
    return f'[{OWNER_MAP.get(name, "unknown")}]'


def offset_to_line(text: str, pos: int) -> int:
    return text.count('\n', 0, pos) + 1


def mask_blocks(text: str, tags: tuple[str, ...]) -> str:
    """Replace matched HTML tag blocks with same-line-count spaces so line numbers are preserved."""
    pat = re.compile(r'<(' + '|'.join(tags) + r')\b[\s\S]*?</\1>', re.IGNORECASE)

    def _repl(m: re.Match[str]) -> str:
        return re.sub(r'[^\n]', ' ', m.group(0))

    return pat.sub(_repl, text)


class QuizDetailsCounter(HTMLParser):
    """Accurately count <details> inside .quiz containers (with fallback to total <details>)."""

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
    if parser.has_quiz_div and parser.quiz_details > 0:
        return parser.quiz_details, parser.total_details
    return parser.total_details, parser.total_details


def extract_trace_steps(text: str) -> list[int]:
    steps = []
    for m in re.finditer(r'lecture_06\.json(?:&amp;|&|%26)step=(\d+)', text):
        steps.append(int(m.group(1)))
    return steps


class QuietTrackingHandler(http.server.SimpleHTTPRequestHandler):
    """Static file handler that records 4xx/5xx responses per request."""

    http_errors: list[tuple[str, int]] = []

    def log_message(self, format: str, *args) -> None:
        return

    def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
        if self.path != '/favicon.ico':
            self.__class__.http_errors.append((self.path, code))
        super().send_error(code, message, explain)


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def start_local_server(root: Path) -> tuple[ThreadingHTTPServer, int]:
    QuietTrackingHandler.http_errors = []
    handler = functools.partial(QuietTrackingHandler, directory=str(root))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def filter_chrome_console_errors(stderr_text: str) -> list[str]:
    """Extract real JS/network console errors from Chrome stderr while ignoring macOS headless noise."""
    issues = []
    ignore_substrings = [
        'DevTools listening on',
        'Fontconfig',
        'SharedImageManager',
        'GLES2',
        'swiftshader',
        'GPU process',
        'viz_main_impl',
        'nss_util',
        'dbus',
        'policy_loader',
        'sandbox',
        'mach_port',
        'NSWindow',
        'CoreText',
        'DEPRECATED_ENDPOINT',
        'bytes written to file',
        'Check failed: false',
        'GCM',
        'registration_request',
        'google_apis',
        'device_event_log',
        'usb_service',
        'bluetooth',
    ]
    for raw_line in stderr_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if any(ig in line for ig in ignore_substrings):
            continue
        # Real console messages from page JS or failed resource loads
        if (
            'CONSOLE' in line
            or 'Uncaught ' in line
            or 'TypeError' in line
            or 'ReferenceError' in line
            or 'SyntaxError' in line
            or 'Failed to load resource' in line
            or 'MathJax' in line
            or 'http://127.0.0.1' in line
        ):
            issues.append(line)
    return issues


def run_chrome_checks(
    site_root: Path,
    budget_ms: int,
    screenshots_dir: Path | None,
    shot_pages: list[str],
) -> tuple[dict[str, dict], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    results: dict[str, dict] = {}

    if not CHROME_BIN.exists():
        errors.append(f'Chrome binary not found at {CHROME_BIN}')
        return results, errors, warnings

    server, port = start_local_server(REPO_ROOT)
    rel_site = site_root.relative_to(REPO_ROOT).as_posix()

    try:
        for fname in HTML_FILES:
            fpath = site_root / fname
            if not fpath.exists():
                continue
            QuietTrackingHandler.http_errors.clear()
            url = f'http://127.0.0.1:{port}/{rel_site}/{fname}'
            cmd = [
                str(CHROME_BIN),
                '--headless=new',
                '--disable-gpu',
                '--no-sandbox',
                '--enable-logging=stderr',
                '--log-level=2',
                f'--virtual-time-budget={budget_ms}',
                '--dump-dom',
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

            mjx_containers = len(re.findall(r'<mjx-container\b', dom))
            merror_tags = re.findall(r'<g[^>]*data-mml-node="merror"[^>]*>|<mjx-merror\b[^>]*>', dom)
            merror_count = len(merror_tags)

            # Check unrendered TeX in rendered DOM outside code/pre/script/style/svg/mjx-container
            dom_clean = mask_blocks(dom, ('script', 'style', 'pre', 'code', 'svg', 'mjx-container'))
            dom_text = re.sub(r'<[^>]+>', ' ', dom_clean)
            unrendered_matches = [m.group(0) for m in UNRENDERED_TEX_PATTERN.finditer(dom_text)]

            results[fname] = {
                'mjx_containers': mjx_containers,
                'merror_count': merror_count,
                'unrendered_tex': len(unrendered_matches),
                'console_errors': len(console_errs),
                'http_errors': len(http_errs),
            }

            if proc.returncode != 0:
                errors.append(f'{owner_tag(fname)} {fname}: Chrome exited with code {proc.returncode}')
            if http_errs:
                errors.append(f'{owner_tag(fname)} {fname}: HTTP errors during load: {http_errs}')
            if console_errs:
                errors.append(f'{owner_tag(fname)} {fname}: Chrome console errors ({len(console_errs)}): {console_errs[:3]}')
            if merror_count > 0:
                snippets = re.findall(
                    r'(?:data-mml-node="merror"[^>]*>[\s\S]{0,200})|(?:<mjx-merror[\s\S]{0,200})',
                    dom,
                )
                clean_snips = [re.sub(r'<[^>]+>', ' ', s).strip()[:80] for s in snippets[:3]]
                errors.append(f'{owner_tag(fname)} {fname}: {merror_count} mjx-merror node(s): {clean_snips}')
            if unrendered_matches:
                errors.append(
                    f'{owner_tag(fname)} {fname}: {len(unrendered_matches)} unrendered TeX token(s): {unrendered_matches[:5]}'
                )
            if fname != 'index.html' and mjx_containers == 0:
                errors.append(f'{owner_tag(fname)} {fname}: 0 <mjx-container> rendered (MathJax failed to typeset?)')

        if screenshots_dir is not None:
            screenshots_dir.mkdir(parents=True, exist_ok=True)
            for fname in shot_pages:
                if not (site_root / fname).exists():
                    continue
                url = f'http://127.0.0.1:{port}/{rel_site}/{fname}'
                out_png = screenshots_dir / f'l6_{fname.replace(".html", "")}.png'
                cmd = [
                    str(CHROME_BIN),
                    '--headless=new',
                    '--disable-gpu',
                    '--no-sandbox',
                    '--window-size=1440,2600',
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
    parser = argparse.ArgumentParser(description='Validate CS336 Lecture 6 site_l6.')
    parser.add_argument('--static-only', action='store_true', help='Skip headless Chrome checks')
    parser.add_argument('--screenshots', type=Path, default=None, help='Directory to save key page PNG screenshots')
    parser.add_argument(
        '--shot-pages',
        nargs='+',
        default=['index.html', 'module_02.html', 'module_05.html', 'module_10.html'],
        help='Pages to screenshot when --screenshots is set',
    )
    parser.add_argument('--budget', type=int, default=10000, help='Chrome virtual-time-budget in ms')
    parser.add_argument('--json', type=Path, default=None, help='Write JSON report to path')
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    # 1. Check required assets & HTML files existence
    for asset in REQUIRED_ASSETS:
        p = SITE_ROOT / asset
        if not p.exists():
            errors.append(f'{owner_tag(asset)} MISSING asset {asset}')
        elif p.stat().st_size == 0:
            errors.append(f'{owner_tag(asset)} EMPTY asset {asset}')

    file_ids: dict[str, set[str]] = {}
    file_texts: dict[str, str] = {}
    for fname in HTML_FILES:
        p = SITE_ROOT / fname
        if not p.exists():
            errors.append(f'{owner_tag(fname)} MISSING {fname}')
            continue
        text = p.read_text(encoding='utf-8')
        file_texts[fname] = text

        # Collect ids & check duplicates with line numbers
        id_lines: dict[str, list[int]] = {}
        for m in re.finditer(r'\bid="([^"]+)"', text):
            id_val = m.group(1)
            line_no = offset_to_line(text, m.start())
            id_lines.setdefault(id_val, []).append(line_no)
        file_ids[fname] = set(id_lines.keys())
        for id_val, lines in sorted(id_lines.items()):
            if len(lines) > 1:
                errors.append(f'{owner_tag(fname)} {fname}: duplicate id="{id_val}" at lines {lines}')

    all_trace_steps: set[int] = set()
    module_stats: dict[str, dict] = {}
    total_cjk = 0
    total_svgs = 0
    total_cards = 0
    total_quizzes = 0

    for fname in HTML_FILES:
        if fname not in file_texts:
            continue
        p = SITE_ROOT / fname
        text = file_texts[fname]

        # Head essentials
        if 'name="viewport"' not in text:
            errors.append(f'{owner_tag(fname)} {fname}: missing viewport meta')
        if 'href="style.css"' not in text:
            errors.append(f'{owner_tag(fname)} {fname}: missing style.css link')
        if 'src="math.js"' not in text:
            errors.append(f'{owner_tag(fname)} {fname}: missing math.js script')
        if 'src="vendor/tex-svg.js"' not in text:
            errors.append(f'{owner_tag(fname)} {fname}: missing vendor/tex-svg.js script')

        # Sidebar active link & nav completeness
        aside_m = re.search(r'<aside\s+class="sidebar"[^>]*>([\s\S]*?)</aside>', text)
        if not aside_m:
            errors.append(f'{owner_tag(fname)} {fname}: missing <aside class="sidebar">')
        else:
            aside_html = aside_m.group(1)
            active_links = re.findall(
                r'<a\s+[^>]*href="([^"]+)"[^>]*class="[^"]*\bactive\b[^"]*"|<a\s+[^>]*class="[^"]*\bactive\b[^"]*"[^>]*href="([^"]+)"',
                aside_html,
            )
            active_hrefs = [a or b for a, b in active_links]
            if active_hrefs != [fname]:
                errors.append(f'{owner_tag(fname)} {fname}: sidebar active mismatch: {active_hrefs} (expected {[fname]})')

            nav_m = re.search(r'<nav[^>]*>([\s\S]*?)</nav>', aside_html)
            if not nav_m:
                errors.append(f'{owner_tag(fname)} {fname}: missing <nav> inside sidebar')
            else:
                nav_hrefs = re.findall(r'href="([^"]+)"', nav_m.group(1))
                if nav_hrefs != HTML_FILES:
                    errors.append(f'{owner_tag(fname)} {fname}: sidebar <nav> links mismatch: {nav_hrefs}')

        # Check all hrefs (broken files, placeholder #, broken anchors)
        for m in re.finditer(r'href="([^"]+)"', text):
            href = m.group(1)
            line_no = offset_to_line(text, m.start())
            if href == '#':
                errors.append(f'{owner_tag(fname)} {fname}:{line_no}: placeholder href="#"')
                continue
            if href.startswith(('http://', 'https://', 'mailto:', 'javascript:')):
                continue
            base, _sep, frag = href.partition('#')
            target = (p.parent / unquote(base)).resolve() if base else p.resolve()
            if base and not target.exists():
                errors.append(f'{owner_tag(fname)} {fname}:{line_no}: broken href "{href}" -> {target}')
            if frag and target.suffix == '.html' and target.parent == SITE_ROOT.resolve() and target.name in file_ids:
                if frag not in file_ids[target.name]:
                    errors.append(f'{owner_tag(fname)} {fname}:{line_no}: broken anchor "{href}" (id "{frag}" not in {target.name})')

        # Check all src attributes
        for m in re.finditer(r'src="([^"]+)"', text):
            src = m.group(1)
            line_no = offset_to_line(text, m.start())
            if not src.startswith(('http://', 'https://', 'data:')):
                target = (p.parent / unquote(src)).resolve()
                if not target.exists():
                    errors.append(f'{owner_tag(fname)} {fname}:{line_no}: broken src "{src}"')

        # Check inline <svg> XML well-formedness, viewBox, and strict ban on LaTeX inside <svg>
        svg_matches = list(re.finditer(r'<svg\b[\s\S]*?</svg>', text))
        for idx, sm in enumerate(svg_matches, 1):
            svg_str = sm.group(0)
            line_no = offset_to_line(text, sm.start())
            if 'viewBox=' not in svg_str:
                warnings.append(f'{owner_tag(fname)} {fname}:{line_no}: SVG #{idx} missing viewBox')
            try:
                ET.fromstring(svg_str)
            except ET.ParseError as e:
                errors.append(f'{owner_tag(fname)} {fname}:{line_no}: SVG #{idx} XML parse error: {e}')
            latex_hits = [lm.group(0) for lm in SVG_LATEX_PATTERNS.finditer(svg_str)]
            if latex_hits:
                errors.append(
                    f'{owner_tag(fname)} {fname}:{line_no}: SVG #{idx} contains forbidden LaTeX tokens {latex_hits[:5]}'
                )

        # Check offline-missing MathJax extensions outside script/style/pre/code
        masked_no_code = mask_blocks(text, ('script', 'style', 'pre', 'code'))
        for fm in FORBIDDEN_MATHJAX_CMDS.finditer(masked_no_code):
            line_no = offset_to_line(masked_no_code, fm.start())
            errors.append(
                f'{owner_tag(fname)} {fname}:{line_no}: forbidden offline-missing MathJax command "{fm.group(0)}"'
            )

        # Check MathJax delimiter balance outside script/style/pre/code/svg
        body_clean = mask_blocks(text, ('script', 'style', 'pre', 'code', 'svg'))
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

        for dm in SUSPICIOUS_DOLLAR_TEX.finditer(body_clean):
            line_no = offset_to_line(body_clean, dm.start())
            warnings.append(
                f'{owner_tag(fname)} {fname}:{line_no}: suspicious single-dollar TeX "${dm.group(1)}$" (use \\(...\\))'
            )

        # Trace steps in this file
        steps_in_file = sorted(set(extract_trace_steps(text)))
        for st in steps_in_file:
            if not (1 <= st <= 442):
                errors.append(f'{owner_tag(fname)} {fname}: out-of-range trace step {st} (valid 1..442)')
            elif fname != 'index.html':
                all_trace_steps.add(st)

        # Module-specific checks
        if fname != 'index.html':
            nf_m = re.search(r'<div\s+class="nav-footer"[^>]*>([\s\S]*?)</div>', text)
            if not nf_m:
                errors.append(f'{owner_tag(fname)} {fname}: missing .nav-footer')
            else:
                nf_hrefs = re.findall(r'href="([^"]+)"', nf_m.group(1))
                if nf_hrefs != EXPECTED_NAV[fname]:
                    errors.append(
                        f'{owner_tag(fname)} {fname}: .nav-footer mismatch {nf_hrefs} != {EXPECTED_NAV[fname]}'
                    )

            main_m = re.search(r'<main[^>]*>([\s\S]*?)</main>', text)
            main_html = main_m.group(1) if main_m else text
            main_no_svg = mask_blocks(main_html, ('script', 'style', 'svg'))
            main_text = re.sub(r'<[^>]+>', ' ', main_no_svg)
            cjk = len(re.findall(r'[\u4e00-\u9fff]', main_text))

            quizzes, all_details = count_quizzes(main_html)

            cards = len(re.findall(r'class="[^"]*\bpaper-card\b[^"]*"', text))
            h2s = len(re.findall(r'<h2\b', main_html))
            svg_count = len(svg_matches)

            total_cjk += cjk
            total_svgs += svg_count
            total_cards += cards
            total_quizzes += quizzes

            if cjk < 6200:
                warnings.append(f'{owner_tag(fname)} {fname}: CJK count {cjk} < 6200 (target 7000+)')
            elif cjk < 7000:
                warnings.append(f'{owner_tag(fname)} {fname}: CJK count {cjk} is between 6200 and 7000 (target 7000+)')
            if svg_count < 2:
                errors.append(f'{owner_tag(fname)} {fname}: SVG count {svg_count} < 2')
            if cards < 1:
                errors.append(f'{owner_tag(fname)} {fname}: .paper-card count {cards} < 1')
            if quizzes != 5:
                errors.append(f'{owner_tag(fname)} {fname}: quiz <details> count {quizzes} != 5 (total <details>={all_details})')

            exp_lo, exp_hi = EXPECTED_MODULE_STAGES[fname]
            in_range_steps = [s for s in steps_in_file if exp_lo <= s <= exp_hi]
            if not in_range_steps:
                errors.append(
                    f'{owner_tag(fname)} {fname}: no trace step chips in expected range {exp_lo}..{exp_hi} (found {steps_in_file[:10]})'
                )

            module_stats[fname] = {
                'size_kb': round(p.stat().st_size / 1024, 1),
                'cjk': cjk,
                'h2': h2s,
                'cards': cards,
                'svgs': svg_count,
                'quizzes': quizzes,
                'steps': steps_in_file,
                'in_range_steps': len(in_range_steps),
            }
        else:
            module_stats[fname] = {
                'size_kb': round(p.stat().st_size / 1024, 1),
                'cjk': len(re.findall(r'[\u4e00-\u9fff]', re.sub(r'<[^>]+>', ' ', mask_blocks(text, ('script', 'style', 'svg'))))),
                'h2': len(re.findall(r'<h2\b', text)),
                'cards': len(re.findall(r'class="[^"]*\bpaper-card\b[^"]*"', text)),
                'svgs': len(svg_matches),
                'quizzes': 0,
                'steps': steps_in_file,
                'in_range_steps': len(steps_in_file),
            }

    # Check 4 major trace stages coverage
    stage_summary = []
    for label, lo, hi in FOUR_STAGES:
        covered = sorted(s for s in all_trace_steps if lo <= s <= hi)
        stage_summary.append((label, lo, hi, len(covered)))
        if not covered:
            errors.append(f'Trace stage uncovered: {label} (steps {lo}..{hi})')

    # 2. Headless Chrome real MathJax rendering & console check
    chrome_results: dict[str, dict] = {}
    if not args.static_only:
        c_res, c_errs, c_warns = run_chrome_checks(
            SITE_ROOT,
            budget_ms=args.budget,
            screenshots_dir=args.screenshots,
            shot_pages=args.shot_pages,
        )
        chrome_results = c_res
        errors.extend(c_errs)
        warnings.extend(c_warns)

    # 3. Print formatted summary table
    print('=' * 116)
    print(f'{"File":15s} | {"KB":>6s} | {"CJK":>6s} | {"H2":>2s} | {"SVG":>3s} | {"Card":>4s} | {"Quiz":>4s} | {"Steps":>5s} | {"MJX":>4s} | {"MErr":>4s} | {"UnTex":>5s} | {"ConErr":>6s}')
    print('-' * 116)
    for fname in HTML_FILES:
        st = module_stats.get(fname)
        if not st:
            print(f'{fname:15s} | MISSING')
            continue
        cr = chrome_results.get(fname, {})
        mjx_s = str(cr['mjx_containers']) if 'mjx_containers' in cr else '-'
        merr_s = str(cr['merror_count']) if 'merror_count' in cr else '-'
        utex_s = str(cr['unrendered_tex']) if 'unrendered_tex' in cr else '-'
        cerr_s = str(cr['console_errors']) if 'console_errors' in cr else '-'
        print(
            f'{fname:15s} | {st["size_kb"]:6.1f} | {st["cjk"]:6d} | {st["h2"]:2d} | {st["svgs"]:3d} | '
            f'{st["cards"]:4d} | {st["quizzes"]:4d} | {len(st["steps"]):5d} | {mjx_s:>4s} | {merr_s:>4s} | {utex_s:>5s} | {cerr_s:>6s}'
        )
    print('=' * 116)
    mod_count = sum(1 for f in HTML_FILES[1:] if f in module_stats)
    avg_cjk = total_cjk // mod_count if mod_count else 0
    total_mjx = sum(v.get('mjx_containers', 0) for v in chrome_results.values())
    print(
        f'MODULES: {mod_count}/10 | Total CJK={total_cjk:,} (avg {avg_cjk:,}/mod) | '
        f'SVGs={total_svgs} | Cards={total_cards} | Quizzes={total_quizzes} | '
        f'Unique Trace Steps={len(all_trace_steps)} | Rendered MJX={total_mjx}'
    )
    print('TRACE STAGES:', ' | '.join(f'{lbl}: {cnt} steps' for lbl, _lo, _hi, cnt in stage_summary))
    print('-' * 116)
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
                    'stages': stage_summary,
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
