"""CL1154 section 2, on the PC, ONLY after the approval of the move: brings the 32 formal reference shards of seed 08 from 139 through the PC to 241.
usage: python -I -B fetch_refs.py CONF.json LEDGER_S08.jsonl NEW_FOLDER      CONF as MOVE_CONF.json plus "formal139" and "ref241"
  1 one connection to 139 (ssh.exe), pick_refs_139.py: tar stream of 32 shards      2 every shard compared with the PC's own formal ledger of seed 08
  3 writes send_2_1.sh to send_2_4.sh for 241 (ssh_log.py): eight shards each, carried as base 32 text behind one line, digests compared on 241 after unpacking
It does not send them. Exit 0, 4 something differs (the folder stays as evidence)."""
import base64
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent
conf, ledger, out = json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]).read_bytes(), Path(sys.argv[3])
sha = lambda raw: hashlib.sha256(raw).hexdigest()
out.mkdir(parents=True)
r = subprocess.run(conf["cmd139"] + ["/usr/bin/python3 -I -B - %s %s" % (conf["formal139"], sha(ledger))], input=(H / "pick_refs_139.py").read_bytes(), capture_output=True, timeout=1800)
(out / "answer_139.txt").write_bytes(r.stderr)
if r.returncode or b"PICK_OK 32" not in r.stderr:
    print("FETCH_REFUSED", r.returncode, r.stderr.decode("utf-8", "replace")[-300:])
    sys.exit(4)
rows = [json.loads(x) for x in ledger.splitlines()]
picks = [rows[k * 5858 // 32] for k in range(32)]
got = {}
with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
    for m in t:
        got[m.name] = t.extractfile(m).read()
bad = [p["file"] for p in picks if sha(got.get(p["file"], b"")) != p["sha256"]]
if bad or len(got) != 32:
    print("FETCH_BAD", len(got), bad)
    sys.exit(4)
(out / "w").mkdir()
for n, raw in got.items():
    (out / n).write_bytes(raw)
print("FETCH_OK shards 32 actions", sum(p["n_actions"] for p in picks), "bytes", sum(len(x) for x in got.values()))
for k in range(4):
    part, buf = picks[8 * k:8 * k + 8], io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as t:
        for p in part:
            i = tarfile.TarInfo(p["file"])
            i.size, i.mode = len(got[p["file"]]), 0o600
            t.addfile(i, io.BytesIO(got[p["file"]]))
    b32 = base64.b32encode(buf.getvalue()).decode()
    text = "".join(b32[j:j + 76] + "\n" for j in range(0, len(b32), 76))
    script = """set -eu
# CL1154 section 2, on 241: reference shards %d of 4 (formal ledger of seed 08, from 139). Writes only below cl1138_gpu1/s08/ref_formal.
umask 077
cd %s; [ -d w ]; [ ! -e part_%d.ok ]
head -c %d | base32 -d | tar -xf -
sha256sum -c --quiet --strict <<'SUMS'
%sSUMS
echo ok > part_%d.ok; echo "REFS_OK part %d shards $(ls w | wc -l) $(date -Iseconds)"
""" % (k + 1, conf["ref241"], k + 1, len(text), "".join("%s  %s\n" % (p["sha256"], p["file"]) for p in part), k + 1, k + 1)
    head, tail = script.split("base32 -d | tar -xf -\n")
    (out / ("send_2_%d.sh" % (k + 1))).write_bytes((head + "base32 -d | tar -xf -\n" + text + tail).encode())
    print("SEND", k + 1, sha((out / ("send_2_%d.sh" % (k + 1))).read_bytes()), (out / ("send_2_%d.sh" % (k + 1))).stat().st_size)
