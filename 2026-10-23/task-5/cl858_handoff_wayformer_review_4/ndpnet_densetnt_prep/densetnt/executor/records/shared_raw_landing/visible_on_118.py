import hashlib
import json
from pathlib import Path
import sys

root = Path("/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202")
training = root/"training"
member = root/"membership_v1"
table = (training/"SHA256SUMS_RAW_TRAIN.txt").read_bytes()
cert = (member/"complete.json").read_bytes()
assert hashlib.sha256(table).hexdigest() == "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c"
assert hashlib.sha256(cert).hexdigest() == "59c1e75c329131865934d3204c1aff87a2f5018a3def2d47d10a79c4e8c14b15"
metadata = json.loads(cert)
shards = {name.lstrip("*"): sha for sha, name in [line.split(maxsplit=1) for line in table.decode().splitlines()]}
first = "training.tfrecord-00008-of-01000"
files = [(training/first, shards[first]), (member/"membership.jsonl", metadata["membership"]["sha256"])]
files.extend((member/("order_" + seed + ".jsonl"), metadata["orders"][seed]["sha256"])
             for seed in ("20261006", "20261007", "20261008"))
if sys.argv[1] == "first":
    for path, expected in files:
        sha = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(4*1024*1024), b""):
                sha.update(block)
        assert sha.hexdigest() == expected, path
        print("118_VERIFIED", path, path.stat().st_size, expected, flush=True)
visible = [training/name for name in sorted(shards) if (training/name).is_file()]
size = sum(p.stat().st_size for p in visible)
print("118_VISIBLE", len(visible), size, flush=True)
if sys.argv[1] == "all":
    assert len(visible) == 100 and size == 43399739986
