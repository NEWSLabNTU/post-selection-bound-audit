"""Freeze scoped test inputs in advance. Refuse an occupied evidence location."""
from pathlib import Path
import datetime
import hashlib
import json
import os

here=Path(__file__).resolve().parent
base=here.parent.parent
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
files=list(here.glob("*.py"))+[here/"TEST_PLAN.json",here/"origins.json",
      base/"cl827_matrix_s1/TEST_PLAN.json",here.parent/"prepare_regression.py"]
for rev in ("10","11","12"):
    src=base/f"amendment04_revision{rev}_candidate/amendment04"
    files.extend([src/"cl286_truth.py",src/"cl286_runtime.py"])
for rev, name in [("11","test_exit_evidence_revision11.py"),("12","test_child_exit_revision10.py")]:
    files.append(base/f"amendment04_revision{rev}_candidate/amendment04/tests"/name)
known={"cl286_truth.py":"b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611",
       "cl286_runtime.py":"92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d"}
for name,digest in known.items():
    assert sha(base/"amendment04_revision12_candidate/amendment04"/name)==digest,name
for name,row in json.loads((here/"origins.json").read_bytes()).items():
    assert sha(Path(row["source"]))==row["source_sha256"] and sha(here/name)==row["output_sha256"],name
    files.append(Path(row["source"]))
record=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            plan=sha(here/"TEST_PLAN.json"),
            files={Path(os.path.relpath(p,here)).as_posix():sha(p) for p in files})
with (here/"before.json").open("x",encoding="utf-8") as stream:
    json.dump(record,stream,indent=2)
print(record["at"],record["plan"],sha(here/"before.json"),len(record["files"]))
