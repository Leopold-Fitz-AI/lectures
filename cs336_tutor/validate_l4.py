from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import unquote
import re, sys

root = Path('/Users/leopoldfitz/Documents/GitHub/lectures/cs336_tutor/site_l4')
files = [root/'index.html'] + [root/f'module_{i:02d}.html' for i in range(1,13)]
errors=[]; warnings=[]; pdf_pages=set(); total_cjk=0
allowed_labs={'attention-cost','hybrid-cost','moe-budget','routing','balance','capacity','cache'}
for path in files:
    if not path.exists(): errors.append(f'MISSING {path.name}'); continue
    text=path.read_text(encoding='utf-8'); soup=BeautifulSoup(text,'html.parser')
    ids=[x['id'] for x in soup.select('[id]')]
    dup={x for x in ids if ids.count(x)>1}
    if dup: errors.append(f'{path.name}: duplicate ids {dup}')
    if not soup.select_one('meta[name="viewport"]'): errors.append(f'{path.name}: viewport missing')
    for a in soup.select('a[href]'):
        href=a['href']
        if href=='#': errors.append(f'{path.name}: placeholder href')
        if href.startswith(('http://','https://','mailto:')): continue
        base, sep, frag=href.partition('#')
        target=(path.parent/unquote(base)).resolve() if base else path.resolve()
        if base and not target.exists(): errors.append(f'{path.name}: broken href {href}')
        if frag:
            if target.suffix=='.html' and target.exists():
                ts=BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser')
                if not ts.find(id=frag): errors.append(f'{path.name}: missing anchor {href}')
            elif not base and frag not in ids: errors.append(f'{path.name}: missing local anchor {href}')
        m=re.search(r'lecture_04\.pdf#page=(\d+)',href)
        if m: pdf_pages.add(int(m.group(1)))
    for s in soup.select('[src]'):
        src=s['src']
        if not src.startswith(('http://','https://','data:')) and not (path.parent/src).exists(): errors.append(f'{path.name}: broken src {src}')
    for lab in soup.select('[data-lab]'):
        if lab['data-lab'] not in allowed_labs: errors.append(f'{path.name}: unknown lab {lab["data-lab"]}')
    for button in soup.select('button'):
        known=button.has_attr('data-complete') or button.has_attr('data-reset-progress') or button.has_attr('data-quiz-expand') or button.has_attr('data-quiz-collapse') or any(c in button.get('class',[]) for c in ['menu-button','nav-backdrop','nav-close','back-top'])
        if not known: errors.append(f'{path.name}: potentially unbound button {button.get_text(strip=True)[:30]}')
    if path.name!='index.html':
        for script in soup(['script','style']): script.decompose()
        visible=soup.get_text(' ',strip=True); cjk=len(re.findall(r'[\u4e00-\u9fff]',visible)); total_cjk+=cjk
        h2=len(soup.select('.content > h2')); quizzes=len(soup.select('.quiz details')); svg=len(soup.select('svg'))
        expected=path.stem.split('_')[1]
        if not soup.select_one(f'[data-complete="{expected}"]'): errors.append(f'{path.name}: wrong completion id')
        if quizzes!=5: errors.append(f'{path.name}: quiz count {quizzes}')
        if h2<7 or h2>12: warnings.append(f'{path.name}: h2 count {h2}')
        if cjk<4000: warnings.append(f'{path.name}: CJK count {cjk}')
        if svg<1: errors.append(f'{path.name}: no SVG')
        print(f'{path.name}: CJK={cjk}, H2={h2}, quizzes={quizzes}, SVG={svg}, labs={[x["data-lab"] for x in soup.select("[data-lab]")]}')
missing=set(range(1,61))-pdf_pages
if missing: errors.append(f'PDF coverage missing pages: {sorted(missing)}')
print(f'\nPDF linked pages: {len(pdf_pages)}/60; module CJK total: {total_cjk}')
for w in warnings: print('WARNING',w)
for e in errors: print('ERROR',e)
print(f'RESULT: {len(errors)} errors, {len(warnings)} warnings')
sys.exit(1 if errors else 0)
