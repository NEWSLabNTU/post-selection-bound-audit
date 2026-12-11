"""Run the frozen local matrix, stopping with first observed output intact."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

here = Path(__file__).resolve().parent
base = here.parent.parent
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
                  PYTHONDONTWRITEBYTECODE="1")
pins=json.loads((here/"before.json").read_bytes())
for relative, digest in pins["files"].items():
    assert hashlib.sha256((here/relative).read_bytes()).hexdigest()==digest, relative
checks=json.loads((here/"TEST_PLAN.json").read_bytes())["run_order"]
for label in checks:
    argv=[sys.executable,"-B"]
    if label=="child_exit_24":
        argv += [str(base/"amendment04_revision12_candidate/amendment04/tests/test_child_exit_revision10.py"),
                 str(here/"records"/"child_exit_24")]
    else:
        argv += [str(here/("run_journal.py" if label=="journal_two_generations" else label))]
    path=here/"records"/label
    with open(str(path)+".out","xb") as out, open(str(path)+".err","xb") as err:
        started=time.time()
        proc=subprocess.run(argv,stdout=out,stderr=err,cwd=here)
    result=dict(argv=argv,label=label,started=started,ended=time.time(),rc=proc.returncode,
                expected_returncode=0)
    with open(str(path)+".result.json","x") as stream:
        json.dump(result,stream,indent=2)
    print(json.dumps(result),flush=True)
    if proc.returncode:
        sys.exit(proc.returncode)
