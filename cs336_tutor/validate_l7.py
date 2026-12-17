#!/usr/bin/env python3
"""Validation suite for CS336 Lecture 7 study guide (cs336_tutor/site_l7/)."""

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
from urllib.parse import unquote

ROOT = Path("/Users/leopoldfitz/Documents/GitHub/lectures/cs336_tutor/site_l7")
TRACE_PATH = Path("/Users/leopoldfitz/Documents/GitHub/lectures/var/traces/lecture_07.json")
CHROME_BIN = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

MODULE_FILES = [f"module_{i:02d}.html" for i in range(1, 11)]
ALL_HTML = ["index.html"] + MODULE_FILES

EXPECTED_NAV = {
    "module_01.html": ("index.html", "module_02.html"),
    "module_02.html": ("module_01.html", "module_03.html"),
    "module_03.html": ("module_02.html", "module_04.html"),
    "module_04.html": ("module_03.html", "module_05.html"),
    "module_05.html": ("module_04.html", "module_06.html"),
    "module_06.html": ("module_05.html", "module_07.html"),
    "module_07.html": ("module_06.html", "module_08.html"),
    "module_08.html": ("module_07.html", "module_09.html"),
    "module_09.html": ("module_08.html", "module_10.html"),
    "module_10.html": ("module_09.html", "index.html"),
}

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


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
        tag = tag.lower()
        if self.skip_tag:
            return
        # Self-closing non-void tags in HTML are ignored if svg/void; otherwise no stack push.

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
            # Try to recover if tag is deeper in stack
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


def load_trace() -> list[dict]:
    if not TRACE_PATH.exists():
        return []
    data = json.loads(TRACE_PATH.read_text(encoding="utf-8"))
    return data.get("steps", [])


def mathjs_allows_single_dollar(root: Path) -> bool:
    math_js = root / "math.js"
    if not math_js.exists():
        return False
    txt = math_js.read_text(encoding="utf-8")
    m = re.search(r"inlineMath\s*:\s*\[([^\]]+)\]", txt)
    if not m:
        return False
    return "'$'" in m.group(1) or '"$"' in m.group(1)


def check_file(
    path: Path,
    file_ids: dict[str, set[str]],
    trace_steps: list[dict],
    allows_single_dollar: bool,
    errors: list[str],
    warnings: list[str],
) -> dict:
    text = path.read_text(encoding="utf-8")
    name = path.name
    stats = {
        "name": name,
        "size_kb": path.stat().st_size / 1024.0,
        "cjk": 0,
        "h2": 0,
        "svgs": 0,
        "quizzes": 0,
        "tables": 0,
        "pre_blocks": 0,
        "trace_steps": set(),
    }

    # 1. Basic head/asset checks
    if "<!DOCTYPE html>" not in text[:200] and "<!doctype html>" not in text[:200]:
        errors.append(f"{name}: missing <!DOCTYPE html>")
    if 'name="viewport"' not in text:
        errors.append(f"{name}: missing viewport meta")
    for asset in ("style.css", "math.js", "vendor/tex-svg.js"):
        if asset not in text:
            errors.append(f"{name}: does not reference {asset}")

    # 2. HTML tag balance check
    checker = TagBalanceChecker()
    checker.feed(text)
    tag_errs = checker.finish()
    for te in tag_errs[:5]:
        errors.append(f"{name}: HTML tag error: {te}")
    if len(tag_errs) > 5:
        errors.append(f"{name}: ... and {len(tag_errs) - 5} more HTML tag errors")

    # 3. Sidebar active link check
    aside_m = re.search(r'<aside\s+class="sidebar"[^>]*>([\s\S]*?)</aside>', text)
    if not aside_m:
        errors.append(f"{name}: missing <aside class=\"sidebar\">")
    else:
        aside_html = aside_m.group(1)
        active_links = re.findall(
            r'<a\s+[^>]*class="[^"]*\bactive\b[^"]*"[^>]*href="([^"]+)"|<a\s+[^>]*href="([^"]+)"[^>]*class="[^"]*\bactive\b[^"]*"',
            aside_html,
        )
        active_hrefs = [a or b for a, b in active_links]
        if active_hrefs != [name]:
            errors.append(f"{name}: sidebar active mismatch: got {active_hrefs}, expected [{name!r}]")

    # 4. Internal hrefs & trace step links
    max_step = len(trace_steps)
    for m in re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>([\s\S]*?)</a>', text):
        href_raw, link_inner = m.group(1), m.group(2)
        href = href_raw.replace("&amp;", "&")
        if href == "#":
            errors.append(f"{name}: placeholder href='#'")
            continue
        if href.startswith(("http://", "https://", "mailto:")):
            # Check trace links
            if "lecture_07.json" in href:
                sm = re.search(r"[?&]step=(\d+)", href)
                if not sm:
                    errors.append(f"{name}: trace link missing step=N: {href}")
                else:
                    step_num = int(sm.group(1))
                    if step_num < 1 or (max_step > 0 and step_num > max_step):
                        errors.append(
                            f"{name}: trace step {step_num} out of range [1, {max_step}]"
                        )
                    else:
                        stats["trace_steps"].add(step_num)
                    # Check chip label consistency if label looks like "step N"
                    label = re.sub(r"<[^>]+>", "", link_inner).strip()
                    lm = re.fullmatch(r"step\s+(\d+)", label, re.IGNORECASE)
                    if lm and int(lm.group(1)) != step_num:
                        errors.append(
                            f"{name}: trace chip label '{label}' mismatches href step={step_num}"
                        )
            continue

        base, _, frag = href.partition("#")
        target = (path.parent / unquote(base)).resolve() if base else path.resolve()
        if base and not target.exists():
            errors.append(f"{name}: broken href '{href}' -> {target}")
        if frag and target.suffix == ".html" and target.name in file_ids:
            if frag not in file_ids[target.name]:
                errors.append(f"{name}: broken anchor '{href}' (id '{frag}' not found in {target.name})")

    # Also check <link href="...">
    for href in re.findall(r'<link\b[^>]*href="([^"]+)"', text):
        if not href.startswith(("http://", "https://", "data:")):
            if not (path.parent / unquote(href)).exists():
                errors.append(f"{name}: broken <link> href '{href}'")

    # 5. All src attributes
    for src in re.findall(r'\bsrc="([^"]+)"', text):
        if not src.startswith(("http://", "https://", "data:")):
            if not (path.parent / unquote(src)).exists():
                errors.append(f"{name}: broken src '{src}'")

    # 6. Inline SVGs XML well-formedness
    svgs = re.findall(r"<svg\b[\s\S]*?</svg>", text)
    stats["svgs"] = len(svgs)
    for idx, svg in enumerate(svgs, 1):
        try:
            ET.fromstring(svg)
        except ET.ParseError as exc:
            errors.append(f"{name}: SVG #{idx} XML parse error: {exc}")

    # 7. MathJax delimiter checks (outside script/style/pre/code/svg)
    body_clean = re.sub(r"<(script|style|pre|code|svg)\b[\s\S]*?</\1>", "", text)
    open_inline = len(re.findall(r"\\\(", body_clean))
    close_inline = len(re.findall(r"\\\)", body_clean))
    open_disp = len(re.findall(r"\\\[", body_clean))
    close_disp = len(re.findall(r"\\\]", body_clean))
    double_dollars = len(re.findall(r"\$\$", body_clean))
    if open_inline != close_inline:
        errors.append(f"{name}: unbalanced \\( ({open_inline}) vs \\) ({close_inline})")
    if open_disp != close_disp:
        errors.append(f"{name}: unbalanced \\[ ({open_disp}) vs \\] ({close_disp})")
    if double_dollars % 2 != 0:
        errors.append(f"{name}: odd number of $$ delimiters ({double_dollars})")

    if not allows_single_dollar:
        # Remove $$...$$ blocks and HTML tags, then look for $...$ LaTeX patterns like $\Psi$, $O(p)$, $W_r$
        no_dd = re.sub(r"\$\$[\s\S]*?\$\$", "", body_clean)
        no_tags = re.sub(r"<[^>]+>", " ", no_dd)
        stray_latex = re.findall(r"\$(?:\\[A-Za-z]+|[^$\n]{1,40}[_^\\{}][^$\n]{0,40})\$", no_tags)
        if stray_latex:
            errors.append(
                f"{name}: found {len(stray_latex)} unrendered $...$ math delimiter(s) (math.js uses \\(...\\)): e.g. {stray_latex[:3]}"
            )

    # 8. Module-specific checks
    if name != "index.html":
        # Check .nav-footer or .pager
        nf_m = re.search(
            r'<div\s+class="(?:nav-footer|pager)"[^>]*>([\s\S]*?)</div>', text
        )
        if not nf_m:
            errors.append(f"{name}: missing .nav-footer / .pager")
        else:
            nf_hrefs = re.findall(r'href="([^"]+)"', nf_m.group(1))
            exp = list(EXPECTED_NAV[name])
            valid_navs = [exp]
            if name == "module_10.html":
                valid_navs.append([exp[0]])
            if nf_hrefs not in valid_navs:
                errors.append(f"{name}: nav-footer/pager mismatch {nf_hrefs} != {exp}")

        main_m = re.search(r"<main[^>]*>([\s\S]*?)</main>", text)
        main_html = main_m.group(1) if main_m else text
        main_no_svg = re.sub(r"<(script|style|svg)\b[\s\S]*?</\1>", "", main_html)
        main_text = re.sub(r"<[^>]+>", " ", main_no_svg)
        cjk = len(re.findall(r"[\u4e00-\u9fff]", main_text))
        h2s = len(re.findall(r"<h2\b", main_html))
        quizzes = len(re.findall(r"<details\b", main_html))
        tables = len(re.findall(r"<table\b", main_html))
        pre_blocks = len(re.findall(r"<pre\b", main_html))

        stats["cjk"] = cjk
        stats["h2"] = h2s
        stats["quizzes"] = quizzes
        stats["tables"] = tables
        stats["pre_blocks"] = pre_blocks

        if stats["size_kb"] < 25.0:
            errors.append(f"{name}: file size {stats['size_kb']:.1f} KB < 25 KB (too shallow)")
        elif stats["size_kb"] < 35.0:
            warnings.append(f"{name}: file size {stats['size_kb']:.1f} KB < 35 KB target")

        if cjk < 3000:
            errors.append(f"{name}: CJK char count {cjk} < 3000")
        elif cjk < 4500:
            warnings.append(f"{name}: CJK char count {cjk} < 4500")

        if h2s < 4:
            errors.append(f"{name}: only {h2s} <h2> sections (< 4)")
        if quizzes < 3:
            errors.append(f"{name}: only {quizzes} <details> self-test quizzes (< 3)")
        elif quizzes < 5:
            warnings.append(f"{name}: {quizzes} <details> quizzes (< 5 recommended)")
        if stats["svgs"] < 1:
            errors.append(f"{name}: missing inline SVG diagram")
        if tables < 1:
            warnings.append(f"{name}: no comparison <table> found")
        if pre_blocks < 1:
            warnings.append(f"{name}: no <pre> code block found")
        if (open_inline + open_disp + double_dollars) == 0:
            warnings.append(f"{name}: no MathJax formulas found")
        if not stats["trace_steps"]:
            warnings.append(f"{name}: no lecture_07.json trace step chips found")

    return stats


def run_browser_check(root: Path, filenames: list[str], errors: list[str]) -> None:
    """Serve site_l7 over local HTTP and render each page with headless Chrome."""
    if not CHROME_BIN.exists():
        print("BROWSER CHECK: skipped (Chrome binary not found)")
        return

    not_found_paths: list[str] = []

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:
            pass

        def send_error(self, code: int, message: str | None = None, explain: str | None = None) -> None:
            if code == 404 and self.path != "/favicon.ico":
                not_found_paths.append(self.path)
            super().send_error(code, message, explain)

    handler = functools.partial(QuietHandler, directory=str(root.parent.parent))
    # Serve repo root so ../../images/... resolves cleanly!
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            for fname in filenames:
                url = f"http://127.0.0.1:{port}/cs336_tutor/site_l7/{fname}"
                proc = subprocess.run(
                    [
                        str(CHROME_BIN),
                        "--headless=new",
                        "--disable-gpu",
                        "--no-sandbox",
                        "--virtual-time-budget=4000",
                        "--dump-dom",
                        url,
                    ],
                    capture_output=True,
                    text=True,
                    timeout=20,
                )
                if proc.returncode != 0:
                    errors.append(f"{fname}: headless Chrome failed (rc={proc.returncode})")
                    continue
                dom = proc.stdout
                if fname != "index.html" and "<mjx-container" not in dom:
                    errors.append(f"{fname}: headless Chrome DOM has no rendered <mjx-container> (MathJax failed?)")
                if "Math input error" in dom or "mjx-merror" in dom:
                    errors.append(f"{fname}: MathJax rendered an error (mjx-merror) in DOM")
        finally:
            httpd.shutdown()

    for p in sorted(set(not_found_paths)):
        errors.append(f"HTTP 404 during browser render: {p}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate cs336_tutor/site_l7/")
    parser.add_argument(
        "files",
        nargs="*",
        help="Optional subset of HTML filenames (e.g. module_01.html) to audit",
    )
    parser.add_argument(
        "--browser",
        action="store_true",
        help="Run headless Chrome DOM & MathJax rendering check",
    )
    args = parser.parse_args()

    target_names = args.files if args.files else ALL_HTML
    errors: list[str] = []
    warnings: list[str] = []

    # Check core assets
    for asset in ("style.css", "math.js", "vendor/tex-svg.js"):
        if not (ROOT / asset).exists():
            errors.append(f"MISSING ASSET: {asset}")

    # Preload all ids across all existing HTML files
    file_ids: dict[str, set[str]] = {}
    for fname in ALL_HTML:
        p = ROOT / fname
        if not p.exists():
            if fname in target_names:
                errors.append(f"MISSING FILE: {fname}")
            continue
        txt = p.read_text(encoding="utf-8")
        ids = re.findall(r'\bid="([^"]+)"', txt)
        file_ids[fname] = set(ids)
        if fname in target_names:
            seen: set[str] = set()
            dups: set[str] = set()
            for i in ids:
                if i in seen:
                    dups.add(i)
                seen.add(i)
            if dups:
                errors.append(f"{fname}: duplicate ids {sorted(dups)}")

    trace_steps = load_trace()
    if not trace_steps:
        warnings.append(f"Could not load trace file {TRACE_PATH}")

    allows_single_dollar = mathjs_allows_single_dollar(ROOT)

    total_cjk = 0
    total_svgs = 0
    total_quizzes = 0
    all_steps: set[int] = set()
    existing_targets: list[str] = []

    for fname in target_names:
        p = ROOT / fname
        if not p.exists():
            continue
        existing_targets.append(fname)
        st = check_file(p, file_ids, trace_steps, allows_single_dollar, errors, warnings)
        all_steps |= st["trace_steps"]
        if fname == "index.html":
            print(
                f"{fname:15s} | size={st['size_kb']:5.1f} KB | SVG={st['svgs']}"
            )
        else:
            total_cjk += st["cjk"]
            total_svgs += st["svgs"]
            total_quizzes += st["quizzes"]
            print(
                f"{fname:15s} | size={st['size_kb']:5.1f} KB | CJK={st['cjk']:5d} | "
                f"H2={st['h2']:2d} | tbl={st['tables']} | pre={st['pre_blocks']:2d} | "
                f"SVG={st['svgs']} | quiz={st['quizzes']} | steps={len(st['trace_steps']):2d}"
            )

    if args.browser and existing_targets:
        run_browser_check(ROOT, existing_targets, errors)

    print("-" * 100)
    mod_count = sum(1 for f in existing_targets if f != "index.html")
    if mod_count:
        print(
            f"SUMMARY ({mod_count} modules): CJK={total_cjk:,} (avg {total_cjk // mod_count:,}/mod) | "
            f"SVGs={total_svgs} | Quizzes={total_quizzes} | Unique trace steps={len(all_steps)}"
        )
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"RESULT: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
