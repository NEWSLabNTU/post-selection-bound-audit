from hashlib import sha256
from pathlib import Path
import re

records = Path(__file__).resolve().parent
task = records.parent
root = task.parent
dispatch = task / "DISPATCH_CL729_CODEX_REVIEW_PLANTED_SIGNAL_DESIGN.md"
receipt = task / ("CLAIMS_" + dispatch.stem + ".txt")

def inputs():
    rows = re.findall(r"^(C\d+) \| sha \| T5\\([^|]+?) \| ([a-f0-9]{64})$", dispatch.read_text(encoding="utf-8-sig"), re.M)
    assert len(rows) == 39
    return {tag: (root / name, digest) for tag, name, digest in rows}

if __name__ == "__main__":
    bound = inputs()
    with (records / "bindings.txt").open("x", encoding="utf-8") as out:
        for key, path, want in [("dispatch", dispatch, "07390e3715202df8a28712a4c1b15084a0a9898631eb3c8709d2dba257e48dba")] + [(k,*v) for k,v in bound.items()]:
            got = sha256(path.read_bytes()).hexdigest()
            print(key, path.relative_to(root), want, got, file=out, flush=True)
            assert want == got
        for doc, log, digest in [(dispatch, receipt, sha256(dispatch.read_bytes()).hexdigest())] + [(bound[d][0], bound[r][0], bound[d][1]) for d,r in [("C01","C09"),("C02","C10")]]:
            lines = log.read_text(encoding="utf-8-sig").splitlines()
            print(doc.name, lines[1], lines[-1], file=out, flush=True)
            assert digest in lines[1] and lines[-1] == "RESULT: PASS"
