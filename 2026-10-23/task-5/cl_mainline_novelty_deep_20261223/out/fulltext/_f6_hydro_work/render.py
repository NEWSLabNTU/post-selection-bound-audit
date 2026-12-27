# Renders pages of an openly posted PDF to PNG (for PDFs whose text layer is garbled). PDF is held in memory only.
import sys, os, requests, fitz
key, url, pages, dpi = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 110
base = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), key); os.makedirs(base, exist_ok=True)
r = requests.get(url, headers={"User-Agent": "Mozilla/5.0 literature-reader"}, timeout=60); r.raise_for_status(); b = r.content
d = fitz.open(stream=b, filetype="pdf"); lo, hi = [int(x) for x in pages.split("-")]
for i in range(lo - 1, min(hi, len(d))):
    p = os.path.join(base, "page%02d.png" % (i + 1)); d[i].get_pixmap(dpi=dpi).save(p); print(p)
print("pages", len(d))
