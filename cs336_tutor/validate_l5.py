from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
import re, sys
from urllib.parse import unquote

root = Path('/Users/leopoldfitz/Documents/GitHub/lectures/cs336_tutor/site_l5')
files = [root / 'index.html'] + [root / f'module_{i:02d}.html' for i in range(1, 13)]

errors = []
warnings = []
pdf_pages = set()
total_cjk = 0
total_svgs = 0
total_quizzes = 0
total_cards = 0

expected_nav = {
    'module_01.html': ('index.html', 'module_02.html'),
    'module_02.html': ('module_01.html', 'module_03.html'),
    'module_03.html': ('module_02.html', 'module_04.html'),
    'module_04.html': ('module_03.html', 'module_05.html'),
    'module_05.html': ('module_04.html', 'module_06.html'),
    'module_06.html': ('module_05.html', 'module_07.html'),
    'module_07.html': ('module_06.html', 'module_08.html'),
    'module_08.html': ('module_07.html', 'module_09.html'),
    'module_09.html': ('module_08.html', 'module_10.html'),
    'module_10.html': ('module_09.html', 'module_11.html'),
    'module_11.html': ('module_10.html', 'module_12.html'),
    'module_12.html': ('module_11.html', 'index.html'),
}

# Preload all ids per file
file_ids = {}
for path in files:
    if not path.exists():
        errors.append(f'MISSING {path.name}')
        continue
    text = path.read_text(encoding='utf-8')
    # Strip svg blocks when collecting duplicate html ids (or keep all ids - HTML requires unique ids across whole doc including svg defs!)
    ids = re.findall(r'\bid="([^"]+)"', text)
    file_ids[path.name] = set(ids)
    seen = set()
    dups = set()
    for i in ids:
        if i in seen:
            dups.add(i)
        seen.add(i)
    if dups:
        errors.append(f'{path.name}: duplicate ids {sorted(dups)}')

for path in files:
    if not path.exists():
        continue
    text = path.read_text(encoding='utf-8')

    if 'name="viewport"' not in text:
        errors.append(f'{path.name}: missing viewport meta')

    # Check active sidebar link
    active_links = re.findall(r'<a\s+href="([^"]+)"\s+class="active"|<a\s+class="active"\s+href="([^"]+)"', text)
    active_hrefs = [a or b for a, b in active_links]
    if active_hrefs != [path.name]:
        errors.append(f'{path.name}: sidebar active mismatch: {active_hrefs}')

    # Check all hrefs
    for href in re.findall(r'href="([^"]+)"', text):
        if href == '#':
            errors.append(f'{path.name}: placeholder href #')
            continue
        if href.startswith(('http://', 'https://', 'mailto:')):
            continue
        base, sep, frag = href.partition('#')
        target = (path.parent / unquote(base)).resolve() if base else path.resolve()
        if base and not target.exists():
            errors.append(f'{path.name}: broken href {href} -> {target}')
        if frag and target.suffix == '.html' and target.name in file_ids:
            if frag not in file_ids[target.name]:
                errors.append(f'{path.name}: broken anchor {href}')
        m = re.search(r'lecture_05\.pdf#page=(\d+)', href)
        if m:
            pdf_pages.add(int(m.group(1)))

    # Check all src
    for src in re.findall(r'src="([^"]+)"', text):
        if not src.startswith(('http://', 'https://', 'data:')):
            if not (path.parent / src).exists():
                errors.append(f'{path.name}: broken src {src}')

    # Check SVGs XML well-formedness
    svgs = re.findall(r'<svg[\s\S]*?</svg>', text)
    for idx, svg in enumerate(svgs, 1):
        try:
            ET.fromstring(svg)
        except ET.ParseError as e:
            errors.append(f'{path.name}: SVG #{idx} XML parse error: {e}')

    # Check MathJax delimiters balance in text outside <script>/<style>/<pre>/<code>/<svg>
    body_clean = re.sub(r'<(script|style|pre|code|svg)[\s\S]*?</\1>', '', text)
    open_inline = len(re.findall(r'\\\(', body_clean))
    close_inline = len(re.findall(r'\\\)', body_clean))
    open_disp = len(re.findall(r'\\\[', body_clean))
    close_disp = len(re.findall(r'\\\]', body_clean))
    if open_inline != close_inline:
        errors.append(f'{path.name}: unbalanced \\( ({open_inline}) vs \\) ({close_inline})')
    if open_disp != close_disp:
        errors.append(f'{path.name}: unbalanced \\[ ({open_disp}) vs \\] ({close_disp})')

    # Check nav-footer for modules
    if path.name != 'index.html':
        nf_m = re.search(r'<div class="nav-footer">([\s\S]*?)</div>', text)
        if not nf_m:
            errors.append(f'{path.name}: missing .nav-footer')
        else:
            nf_hrefs = re.findall(r'href="([^"]+)"', nf_m.group(1))
            exp = list(expected_nav[path.name])
            if nf_hrefs != exp:
                errors.append(f'{path.name}: nav-footer mismatch {nf_hrefs} != {exp}')

        # Metrics
        main_m = re.search(r'<main[^>]*>([\s\S]*?)</main>', text)
        main_html = main_m.group(1) if main_m else text
        main_no_svg = re.sub(r'<(script|style|svg)[\s\S]*?</\1>', '', main_html)
        main_text = re.sub(r'<[^>]+>', ' ', main_no_svg)
        cjk = len(re.findall(r'[\u4e00-\u9fff]', main_text))
        quizzes = len(re.findall(r'<details\b', text))
        cards = len(re.findall(r'class="paper-card"', text))
        h2s = len(re.findall(r'<h2\b', main_html))
        mod_pages = sorted({int(x) for x in re.findall(r'lecture_05\.pdf#page=(\d+)', text)})

        total_cjk += cjk
        total_svgs += len(svgs)
        total_quizzes += quizzes
        total_cards += cards

        if cjk < 6000:
            warnings.append(f'{path.name}: CJK count {cjk} < 6000')
        if quizzes < 5:
            errors.append(f'{path.name}: quiz count {quizzes} < 5')
        if len(svgs) < 1:
            errors.append(f'{path.name}: no SVG diagram')

        print(f'{path.name:15s} | size={path.stat().st_size/1024:5.1f} KB | CJK={cjk:5d} | H2={h2s:2d} | cards={cards} | SVG={len(svgs)} | quiz={quizzes} | PDF={mod_pages}')

missing_pages = sorted(set(range(1, 56)) - pdf_pages)
if missing_pages:
    errors.append(f'Missing PDF page links: {missing_pages}')

print('-' * 96)
print(f'TOTAL: 12 modules | CJK={total_cjk:,} (avg {total_cjk//12:,}/mod) | SVGs={total_svgs} | Cards={total_cards} | Quizzes={total_quizzes} | PDF pages={len(pdf_pages)}/55')
for w in warnings:
    print('WARNING:', w)
for e in errors:
    print('ERROR:', e)
print(f'RESULT: {len(errors)} errors, {len(warnings)} warnings')
sys.exit(1 if errors else 0)
