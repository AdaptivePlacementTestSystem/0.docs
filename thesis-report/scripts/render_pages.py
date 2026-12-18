# -*- coding: utf-8 -*-
"""Xuất ảnh trang PDF để rà soát trực quan: python render_pages.py <pdf> <outdir> [pages ví dụ 1-5,12]"""
import sys, os, fitz
pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
doc = fitz.open(pdf)
sel = set()
if len(sys.argv) > 3:
    for part in sys.argv[3].split(','):
        a, _, b = part.partition('-'); sel.update(range(int(a), int(b or a) + 1))
for i, page in enumerate(doc, 1):
    if sel and i not in sel: continue
    page.get_pixmap(dpi=60).save(os.path.join(out, f'p{i:03d}.png'))
print(len(doc))
