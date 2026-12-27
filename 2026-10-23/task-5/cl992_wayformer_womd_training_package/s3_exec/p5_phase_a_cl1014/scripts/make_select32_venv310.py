"""CL1014-03 item Q1: select32_142.sh unchanged except its interpreter (python3 -> the training writer's venv310)."""
import hashlib, pathlib
here = pathlib.Path(__file__).resolve().parent
src = (here / 'select32_142.sh').read_bytes()
assert hashlib.sha256(src).hexdigest() == '88a8915808652966155b1419f7fd2fdc61442498f5cad20d67dd784b39b5c795'
old, new = b"\npython3 -I -B - <<'PY'\n", b"\n/home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'\n"
assert src.count(old) == 1 and src.count(b'python3') == 1
out = src.replace(old, new)
(here / 'select32_142_venv310.sh').write_bytes(out)
print('select32_142_venv310.sh', hashlib.sha256(out).hexdigest())
