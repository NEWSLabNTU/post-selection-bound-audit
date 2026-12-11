"""Use the dispatch-bound SSH wrapper with CL870-local receipts."""
import hashlib
import importlib.util
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
t5 = here.parent.parent
dispatch = here.parent / "DISPATCH_CL870_MTR_241_5090_SHORT_TEST.md"
claim = next(line.split(" | ") for line in dispatch.read_text(encoding="utf-8").splitlines()
             if line.startswith("C07 | sha |"))
path = t5 / claim[2].removeprefix("T5\\")
observed = hashlib.sha256(path.read_bytes()).hexdigest()
if observed != claim[3]:
    raise ValueError(f"SSH wrapper observed={observed} expected={claim[3]}")
spec = importlib.util.spec_from_file_location("cl870_bound_ssh", path)
wrapper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wrapper)
wrapper.LOG = here / "ssh_log"
sys.argv[1:1] = ["10.4.42.241"]
sys.exit(wrapper.main())
