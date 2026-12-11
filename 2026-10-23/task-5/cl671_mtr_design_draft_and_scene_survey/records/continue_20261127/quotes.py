import json
from pathlib import Path

here = Path(__file__).resolve().parent
base = here.parents[2] / "cl447_wayformer_train_h5_build"
sources = [
    ("S3", "REPORT_CL447.md", [28, 31, 34, 38]),
    ("S3", "REPORT_CL447_SUPPLEMENT_11.md", [26, 33]),
    ("S3", "REPORT_CL447_SUPPLEMENT_13.md", [121, 122, 171]),
    ("S4", "REPORT_CL447_FINAL20_20261123_1255.md",
     [89, 249, 251, 252, 258, 265, 782, *range(784,804), 815, *range(817,821)]),
]
with (here/"quotes.jsonl").open("x",encoding="utf-8") as out:
    for item,source,numbers in sources:
        lines=(base/source).read_text(encoding="utf-8").splitlines()
        for n in numbers:
            print(json.dumps(dict(item=item, source=source, line=n, quote=lines[n-1]),ensure_ascii=False),file=out)
