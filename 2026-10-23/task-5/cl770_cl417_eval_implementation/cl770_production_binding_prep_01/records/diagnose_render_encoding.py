import ast
from pathlib import Path
import tokenize

path = Path(__file__).resolve().parents[1] / "render_drafts.py"
blob = path.read_bytes()
text = blob.decode("utf-8", errors="strict")
rows = blob.splitlines()
print("encoding", tokenize.detect_encoding(iter(rows).__next__)[0], "strict_decode", len(text), "line15_hex", rows[14].hex())
for kind, content in (("bytes", blob), ("str", text)):
    try:
        ast.parse(content, filename=path.name)
    except SyntaxError as exc:
        print(kind, repr(exc))
    else:
        print(kind, "parsed")
