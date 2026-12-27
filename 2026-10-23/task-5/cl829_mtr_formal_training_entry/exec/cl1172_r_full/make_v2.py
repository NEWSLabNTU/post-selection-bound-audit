"""v2 of the two programs of make_r2.py: zero_share.py byte for byte; verify_zero_seg.py names the hosts from the START receipts that have one (the receipts of the installed program have none) and counts the others.
usage: python -I -B make_v2.py"""
import difflib, hashlib
from pathlib import Path
a = Path("zero_share.py").read_bytes(); assert hashlib.sha256(a).hexdigest() == "cf486210e620c630326924cb91eb7edaab33815d9a5486c3922da9374b52305a"
Path("v2/zero_share.py").write_bytes(a)
s = Path("verify_zero_seg.py").read_text(encoding="utf-8")
for x, y in (("    hosts = set()\n", "    hosts, unnamed = set(), 0\n"), ("        hosts.add(json.loads(p.read_text()).get(\"host\"))\n", "        name = json.loads(p.read_text()).get(\"host\")\n        hosts, unnamed = hosts | ({name} if name else set()), unnamed + (not name)\n"),
             ("\"hosts\": sorted(map(str, hosts)),", "\"hosts\": sorted(hosts), \"start_receipts_without_host\": unnamed,")):
    assert s.count(x) == 1, x
    s = s.replace(x, y)
Path("v2/verify_zero_seg.py").write_bytes(s.encode())
old = Path("../cl1123_zero/verify_zero_seg.py").read_text(encoding="utf-8")
Path("v2/DIFF_verify_zero_seg.txt").write_bytes("".join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), "installed/verify_zero_seg.py", "cl1172/verify_zero_seg.py", n=0)).encode())
Path("v2/DIFF_zero_share.txt").write_bytes(Path("DIFF_zero_share.txt").read_bytes())
t = Path("sum_zero_r2.py").read_text(encoding="utf-8")
assert t.count('"+".join(') == 2
t = t.replace('"+".join(p[0]["hosts"])', '("+".join(p[0]["hosts"]) or "host_not_named")')
Path("v2/sum_zero_r2.py").write_bytes(t.encode())
u = Path("test_zero_r2_pc.py").read_text(encoding="utf-8")
assert u.count('NEW = Path(__file__).resolve().parent\nsys.path.insert(0, str(NEW.parent / "cl1123_zero"))') == 1
u = u.replace('NEW = Path(__file__).resolve().parent\nsys.path.insert(0, str(NEW.parent / "cl1123_zero"))', 'NEW = Path(__file__).resolve().parent\nsys.path.insert(0, str(NEW.parent.parent / "cl1123_zero"))')
Path("v2/test_zero_r2_pc.py").write_bytes(u.encode())
for p in sorted(Path("v2").glob("*")):
    if p.is_file(): print(hashlib.sha256(p.read_bytes()).hexdigest(), p.name)
