"""usage: python -I -B make_lane.py     the configurations and the carriers for 241 and 133"""
import hashlib, json
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest()
def w(n, d): Path(n).write_bytes((json.dumps(d, indent=1, sort_keys=True) + "\n").encode())
NAS = "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_move_20261214"; X = "/home/thsxw/mtr_formal_241/cl1138_gpu1"; D1, D3 = X + "/s08_share", "/var/tmp/thsxw_mtr08_move_133_20261214"
mc, c3 = json.loads(Path("../../cl1138_gpu1/s08_build_01/MOVE_CONF.json").read_bytes()), json.loads(Path("../../cl1138_gpu1/build_02/pkg_133/CONFIG_133.json").read_bytes())
a = {"nas": NAS, "rows_file": mc["rows_file"], "rows_limit_s": mc["rows_limit_s"], "read_cmd": ["bash", "--noprofile", "--norc", "-s"], "read_script": D1 + "/read_move_241.sh"}
w("CONF_241.json", a); w("CONF_241_DRY.json", dict(a, nas=NAS + "/dry", rows_file=D1 + "/dry/ROWS_DRY.json", dry=True, poll_s=15, limit_s=420))
b = {k: mc[k] for k in ("home139", "table_sha", "token", "rows_file", "rows_limit_s")}; b.update(nas=NAS, rec=D3 + "/rec", gap_s=5, retry_s=60, cmd133=["bash", "-c"], cmd139=[x for x in c3["ssh139"] if x != "-n"])
assert "-n" in c3["ssh139"]; w("CONF_133.json", b); w("CONF_133_DRY.json", dict(b, nas=NAS + "/dry"))
def place(names):
    t = ""
    for n in names:
        x = Path(n).read_bytes(); assert b"\r" not in x and x.endswith(b"\n") and b"\nFILEEND" not in x
        t += "cat > %s <<'FILEEND'\n%sFILEEND\n[ \"$(sha256sum < %s | cut -d' ' -f1)\" = %s ]\n" % (n, x.decode(), n, sha(x))
    return t + "echo DIGESTS_OK %d\n" % len(names)
A = ["nas_box.py", "share_241.py", "read_move_241.sh", "CONF_241.json", "CONF_241_DRY.json"]; B = ["nas_box.py", "move_133.py", "move_s08.py", "move_count.py", "reserve_rows.py", "read_move_133.sh", "read_move_139.sh", "CONF_133.json", "CONF_133_DRY.json"]
out = {"c_place_241.sh": "set -eu\n# 241, CL1191 section 3: places the program that hands the readings to 133 through the NAS, and starts its dry run (ends by itself after 7 min). No card, no labels, deletes nothing\numask 077; mkdir %s; cd %s; mkdir dry; mkdir %s; mkdir %s/dry; echo \"PLACE $(date -Iseconds)\"\n" % (D1, D1, NAS, NAS) + place(A)
  + "tmux new-session -d -s mtr08_share_dry -c %s '/usr/bin/python3 -I -B share_241.py CONF_241_DRY.json 2>&1 | tee dry.log'\nsleep 20; cat dry.log; ls -l --time-style=full-iso %s/dry; echo \"PLACE_END $(date -Iseconds)\"\n" % (D1, NAS),
 "c_place_133.sh": "set -eu\n# 133, CL1191 section 3: places the program of the move and runs it dry: no row is taken. No card, no labels, deletes nothing\numask 077; mkdir %s; cd %s; echo \"PLACE $(date -Iseconds)\"\n" % (D3, D3) + place(B)
  + "/usr/bin/python3 -I -B move_133.py CONF_133_DRY.json dry < /dev/null 2>&1 | tee dry.log\necho \"PLACE_END $(date -Iseconds)\"\n"}
for n, t in out.items(): Path(n).write_bytes(t.encode())
for n in sorted(set(A + B + list(out))): print(sha(Path(n).read_bytes()), n)
