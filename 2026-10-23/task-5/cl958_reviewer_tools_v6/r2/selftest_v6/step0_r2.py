from pathlib import Path
import hashlib
import re
import sys

here = Path(__file__).resolve().parents[1]
root = here.parent.parent
dispatch = root/"cl960_gate_cl958_v6/SUPPLEMENT_03_CL958_V6_REVISION.md"
expected = "f44846504d19f5dd469610ea6206dc855aa5e05d459bc11ac97d97a9f41c3571"
records = here/"records"
records.mkdir(exist_ok=True)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

with (records/"step0_r2.txt").open("x",encoding="utf-8") as out:
    def check(name, actual, want):
        print(name, "observed",actual,"expected",want,file=out,flush=True)
        if actual != want:
            sys.exit("stop: "+name)
    receipt = dispatch.with_name("CLAIMS_"+dispatch.stem+".txt").read_text(encoding="utf-8").splitlines()
    check("dispatch",sha(dispatch),expected)
    check("receipt",receipt[-1],"RESULT: PASS")
    check("receipt identity",receipt[1].split()[-1],expected)
    for doc in (dispatch,root/"cl958_dispatch_reviewer_tools_v6/DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md"):
        for tag,rel,want in re.findall(r"(?m)^(C\d+) \| (?:sha|exec) \| T5\\([^|\n]+?) \| ([a-f0-9]{64})$",doc.read_text(encoding="utf-8")):
            if rel.startswith("cl955_"):
                # Its byte-identical copy is already in the delivered, permitted A4 workspace.
                path=here.parent/"work/a4/1/v5"/Path(rel).name
            else:
                path=root/rel
            check(f"{tag} {path.relative_to(root)}",sha(path),want)
print("Supplement, PASS receipt and bound identities verified.")

