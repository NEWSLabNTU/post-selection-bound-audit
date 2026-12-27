"""CL1163 part B, on the PC: carriers for the approved copy program and lists. Sends nothing.   usage: python -I -B build_nas.py OUT_DIR
send_nas_241.sh / send_nas_133.sh  a new folder with nas_copy.py, pull_139.py, the two approved lists and LIST_S06_FIRST.json (the first pair of NAS_LIST_S06.json: its bytes and seconds are
                                   reported before the rest goes on). They start nothing.
run_copy_241_<TAG>.sh              one tmux session on 241 (copy), the terminal is the only stream, a copy of it in copy_<TAG>.log
run_readback_133_<TAG>.sh          SENT_<TAG>.json has to be in the folder of 133 before; one tmux session on 133 (readback). TAG: S06_FIRST, S06, S08"""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H, O = Path(__file__).resolve().parent, Path(sys.argv[1])
O.mkdir(parents=True)
sha = lambda raw: hashlib.sha256(raw).hexdigest()
D241 = "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/nas_copy_cl1163"
D133 = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/nas_readback_cl1163"
put = {"nas_copy.py": (H / "nas_copy.py").read_bytes(), "pull_139.py": (H.parent / "build_03/pkg_133/pull_139.py").read_bytes()}
put.update({n: (H / n).read_bytes() for n in ("NAS_LIST_S06.json", "NAS_LIST_S08.json")})
for n, d in (("nas_copy.py", "e609c25a5097d77afeea98c412a03c04c69c4f386bf3477ab6d49cdca7d4e9a8"), ("pull_139.py", "c2e55bca39429d8b5fd6e47ed9f00de6bd5647d5b5f773baa94e187dd812e34d"),
             ("NAS_LIST_S06.json", "436b545c34b67cb4bd852d6158340c23482bb9c5791dfe9faeb63b88b0f4f894"), ("NAS_LIST_S08.json", "7bf5e6f2b801f17432247cb26d4bcf45c5fe0454a18a214567e7647da09f6a19")):
    assert sha(put[n]) == d, n                   # the digests of CL1163
put["LIST_S06_FIRST.json"] = (json.dumps(json.loads(put["NAS_LIST_S06.json"])[:1], indent=1) + "\n").encode()
put["SUMS.txt"] = "".join("%s  %s\n" % (sha(r), n) for n, r in sorted(put.items())).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode="w:xz") as t:
    for n, r in sorted(put.items()):
        (O / n).write_bytes(r)
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(r), 0o600
        t.addfile(i, io.BytesIO(r))
b32 = base64.b32encode(buf.getvalue()).decode()
text = "".join(b32[k:k + 76] + "\n" for k in range(0, len(b32), 76))
LISTS = {"S06_FIRST": "LIST_S06_FIRST.json", "S06": "NAS_LIST_S06.json", "S08": "NAS_LIST_S08.json"}
for host, d in (("241", D241), ("133", D133)):
    (O / ("send_nas_%s.sh" % host)).write_bytes(("""set -eu
# CL1163 part B on %s: new folder with the approved copy program and lists. Starts nothing.
umask 077
D=%s; mkdir "$D"; cd "$D"; base32 -d <<'PKG' | tar -xJf -
%sPKG
[ "$(sha256sum < SUMS.txt | cut -d' ' -f1)" = "%s" ]; sha256sum -c --quiet --strict SUMS.txt; echo "NAS_PKG_OK $(date -Iseconds)"; df -B1 --output=avail /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205 | tail -n 1
""" % (host, d, text, sha(put["SUMS.txt"]))).encode())
for tag, lst in LISTS.items():
    for host, d, name, args in (("241", D241, "copy", "copy %s SENT_%s.json" % (lst, tag)), ("133", D133, "readback", "readback %s SENT_%s.json READ_%s.jsonl" % (lst, tag, tag))):
        (O / ("run_%s_%s_%s.sh" % (name, host, tag))).write_bytes(("""set -eu
# CL1163 part B on %s: %s of %s, once, in tmux.
umask 077
cd %s; sha256sum -c --quiet --strict SUMS.txt; %s[ ! -e %s_%s.log ]; ! tmux has-session -t "=cl1163_nas_%s" 2>/dev/null
tmux new-session -d -s cl1163_nas_%s -c "$PWD" "/usr/bin/python3 -I -B nas_copy.py %s 2>&1 | tee %s_%s.log"
for i in $(seq 1 30); do [ -s %s_%s.log ] && break; sleep 1; done; cat %s_%s.log; tmux list-panes -t "=cl1163_nas_%s" -F '#{pane_pid}' || true; echo "SENT_RUN $(date -Iseconds)"
""" % (host, name, tag, d, "[ -s SENT_%s.json ]; " % tag if host == "133" else "", name, tag, name, name, args, name, tag, name, tag, name, tag, name)).encode())
(O / "BUILD.txt").write_bytes("".join("%s  %s\n" % (sha(p.read_bytes()), p.name) for p in sorted(O.iterdir()) if p.is_file()).encode())
print("BUILD_NAS files", len(put), "SUMS", sha(put["SUMS.txt"]))
