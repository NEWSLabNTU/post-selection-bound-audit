import hashlib, sys
py = open(sys.argv[1], "rb").read(); t = open(sys.argv[2], encoding="utf-8").read()
t = t.replace("@@PY@@\n", py.decode("utf-8")).replace("@@SHA@@", hashlib.sha256(py).hexdigest()); assert "@@" not in t
open(sys.argv[3], "xb").write(t.encode("utf-8"))
