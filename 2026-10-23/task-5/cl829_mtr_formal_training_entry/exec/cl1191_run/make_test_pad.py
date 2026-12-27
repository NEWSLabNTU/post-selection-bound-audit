from pathlib import Path
s = Path("../cl1190_run/test_waiters_pc.py").read_text(encoding="utf-8")
assert s.count('waiters_241.py') >= 1 and s.count('pos06/pad4/S0.txt') == 1
s = s.replace('waiters_241.py', 'waiters_241_r2.py').replace('pos06/pad4/S0.txt', 'pos06/pad3/S0.txt')
k = s.index('x = padworld("pad_stop")')
s = s[:k] + '''x = padworld("old_first"); (x / "pos06/zero_g0.log").write_text("t G0_DONE\\n"); (x / "pos06/pad3").mkdir(); calls.clear(); sys.modules.pop("zero_queue", None); rc, o = go(w.pad, x); case("the old waiter was first (pad3 exists): one line, exit 0, nothing started", rc == 0 and not calls and "W4_LEFT" in o, o)
x = padworld("new_first"); (x / "pos06/zero_g0.log").write_text("t G0_DONE\\n"); calls.clear(); sys.modules.pop("zero_queue", None); rc, o = go(w.pad, x); one = len(calls)
so = importlib.util.spec_from_file_location("old3", H.parent / "cl1186_run/wait_pad3.py"); old3 = importlib.util.module_from_spec(so); so.loader.exec_module(old3); old3.missing = lambda *a: []; sys.modules.pop("zero_queue", None)
try: old3.main(x); left = "ran"
except FileExistsError: left = "FileExistsError"
case("the new waiter was first: the old one then ends at its mkdir; one measurement in all", rc == 0 and one == 1 and len(calls) == 1 and left == "FileExistsError", (one, len(calls), left))
calls.clear()
''' + s[k:]
Path("test_waiters_r2_pc.py").write_bytes(s.encode("utf-8"))
