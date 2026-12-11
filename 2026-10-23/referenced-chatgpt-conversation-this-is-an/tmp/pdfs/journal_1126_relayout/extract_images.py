from pathlib import Path
from pypdf import PdfReader

source = Path(r"D:\智慧电车设计与事务\11-26\weekly_personal_research_journal_yiming_lu_nov27.pdf")
out_dir = Path(__file__).resolve().parent / "extracted_images"
out_dir.mkdir(exist_ok=True)
reader = PdfReader(source)
for page_no, page in enumerate(reader.pages, start=1):
    for image_no, image in enumerate(page.images, start=1):
        suffix = Path(image.name).suffix or ".bin"
        target = out_dir / f"page_{page_no}_image_{image_no}{suffix}"
        target.write_bytes(image.data)
        print(target, len(image.data))

