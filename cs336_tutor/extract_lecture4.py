from pathlib import Path
from pypdf import PdfReader

root = Path('/Users/leopoldfitz/Documents/GitHub/lectures')
reader = PdfReader(root / 'lecture_04.pdf')
out = []
for i, page in enumerate(reader.pages, 1):
    out.append(f'\n\n===== PDF PAGE {i} / {len(reader.pages)} =====\n')
    out.append(page.extract_text(extraction_mode='layout') or '')
path = root / 'cs336_tutor' / 'lecture4_source.txt'
path.write_text(''.join(out), encoding='utf-8')
print(f'{len(reader.pages)} pages -> {path}')
