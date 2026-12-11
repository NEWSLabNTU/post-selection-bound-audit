"""Recover the original A0 request bytes from the already-bound SSH receipt."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
SOURCE = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/3132_10.4.42.241"
ORIGINAL = "4bcc4cccdf26d6a36a6aebb04923cfdfad242fd99bb7e71baea6ec3166369c3e"
ARCHIVED = "31527a15b29207bf972341c535985e54b1d2befb87a69a1af7a030c59550e5b2"
STDOUT = "05a78108537bdbcbb72bcea7549c415aed80c58dd240bcb6131cc9842c98268c"


def sha(data):
    return hashlib.sha256(data).hexdigest()


meta = json.loads((SOURCE / "meta.json").read_bytes())
archived = (SOURCE / "request.txt").read_bytes()
if meta["rc"] != 0 or meta["request_sha256"] != ORIGINAL or meta["stdout_sha256"] != STDOUT:
    raise ValueError("#3132 metadata differs")
if sha(archived) != ARCHIVED or sha((SOURCE / "stdout.txt").read_bytes()) != STDOUT:
    raise ValueError("#3132 archived bytes differ")
request = archived.replace(b"\r\n", b"\n")
if sha(request) != ORIGINAL or not request.startswith(b"nvidia-smi "):
    raise ValueError("recovered original A0 request does not match #3132")
with (ROOT / "A0_241_ORIGINAL.sh").open("xb") as stream:
    stream.write(request)
print(f"A0_241_ORIGINAL.sh observed={sha(request)} expected={ORIGINAL}")
