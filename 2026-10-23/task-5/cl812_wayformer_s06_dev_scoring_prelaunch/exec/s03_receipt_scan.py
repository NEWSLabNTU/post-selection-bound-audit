"""Offline inventory of both CL812 supplement 03 SSH calls."""
import hashlib
import json
from pathlib import Path
import re

task = Path(__file__).resolve().parents[1]
logs = task.parent / "cl131_post_seed2_tools/phase_b/ssh_log"
for number, script in ((3552, "S03_INPUTS_241.sh"), (3553, "S03_FOUR_DAY_241.sh")):
    directory = logs / f"{number}_10.4.42.241"
    meta = json.loads((directory/"meta.json").read_bytes())
    print("CALL", number, meta["start"], meta["end"], "expected rc 0 observed", meta["rc"])
    assert meta["rc"] == 0
    for name in ("request", "stdout", "stderr"):
        data = (directory/(name+".txt")).read_bytes()
        if name == "request":
            data = data.replace(b"\r\n", b"\n")
            assert data == (task/"records"/script).read_bytes()
            lines = data.decode().splitlines()
            hits = [(i, line[:100]) for i,line in enumerate(lines,1)
                    if re.search(r"\b(?:sudo|rm|rmdir|mv|kill|pkill|scp|rsync|unlink|write_bytes|mkdir)\b", line)]
            print("request lines", len(lines), "destructive/transfer/write tokens expected [] observed", hits)
            assert not hits
        expected = meta[name+"_sha256"]
        observed = hashlib.sha256(data).hexdigest()
        print(name, "expected", expected, "observed", observed)
        assert expected == observed
