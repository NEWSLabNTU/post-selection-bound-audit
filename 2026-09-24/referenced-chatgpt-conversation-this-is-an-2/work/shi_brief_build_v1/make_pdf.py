from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
import json, hashlib

root = Path(__file__).resolve().parents[2]
build = root / 'work' / 'shi_brief_build_v1' / 'revision'
out = root / 'outputs' / 'shi_jerry_brief_v1'
pdf = out / '固定Agent预算研究_决策简报_20261002_修订版.pdf'
sources = json.loads((build / 'slide_sources.json').read_text(encoding='utf-8'))
images = sorted((build / 'render').glob('slide-*.png'))
assert len(images) == len(sources) == 10
c = canvas.Canvas(str(pdf), pagesize=(960, 540), pageCompression=1)
c.setTitle('固定 Agent 预算研究：阶段进展与方向讨论')
c.setSubject('5页主简报和5页技术附录；供施教授与Jerry讨论研究定位与下一阶段目标')
c.setAuthor('阶段研究汇报')
c.setCreator('阶段决策简报')
for i, image in enumerate(images):
    key = f'page-{i+1}'
    c.bookmarkPage(key)
    c.addOutlineEntry(sources[i]['title'], key, level=0, closed=False)
    c.drawImage(ImageReader(str(image)), 0, 0, width=960, height=540)
    c.showPage()
c.save()
r = PdfReader(str(pdf))
assert len(r.pages) == 10
assert all(abs(float(p.mediabox.width)-960)<.01 and abs(float(p.mediabox.height)-540)<.01 for p in r.pages)
receipt = {
    'pdf': str(pdf), 'pages': len(r.pages), 'slide_size_points': [960,540],
    'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
    'rendered_final_pptx': str(out / '固定Agent预算研究_决策简报_20261002_修订版.pptx'),
    'pdf_reading_copy': 'same verified final-slide renders',
    'render_sha256': {im.name: hashlib.sha256(im.read_bytes()).hexdigest() for im in images}
}
(build / 'pdf_validation.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'PDF saved: {pdf}\nPages: {len(r.pages)}')
