"""CL125 step-6 bench script local tests (no network). Same method as test_tool_a.py: Git Bash runs the script from stdin,
every fake drains stdin first, only the header block is replaced."""
import hashlib
import os
import pathlib
import re
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "tool"
BASH = r"C:\Program Files\Git\bin\bash.exe"
UUID1 = "GPU-1111aaaa-0000-0000-0000-000000000001"


def posix(p):
    s = str(p).replace("\\", "/")
    if re.match(r"^[A-Za-z]:/", s):
        s = "/" + s[0].lower() + s[2:]
    return s


FAKES = {
    "nvidia-smi": r'''cat > /dev/null
case "$*" in
  *"query-compute-apps=gpu_uuid --format=csv,noheader"*) [ "${FAKE_GPU1_APPS:-0}" = 1 ] && echo "''' + UUID1 + r'''"; true ;;
  *query-compute-apps*) echo "gpu_uuid, pid"; [ "${FAKE_GPU1_APPS:-0}" = 1 ] && echo "''' + UUID1 + r''', 999" ;;
  *pci.bus_id,uuid,memory.used*noheader*) echo "00000000:02:00.0, GPU-0000, 8000"; echo "00000000:04:00.0, ''' + UUID1 + r''', ${FAKE_GPU1_USED:-19}" ;;
  *) echo "fake nvidia-smi table" ;;
esac
''',
    "fincore": 'cat > /dev/null\necho "0 0 $*"\n',
    "stat": r'''cat > /dev/null
case "$*" in *0001-autobot-full/0.h5) echo "${FAKE_H5_SIZE:-10747758300}" ;; *) exec /usr/bin/stat "$@" ;; esac
''',
    "uptime": 'cat > /dev/null\necho " 12:00 up 1 day"\n',
    "ps": 'cat > /dev/null\necho "USER PID %CPU"\n',
    "df": r'''cat > /dev/null
case "$*" in *--output=avail*) echo " Avail"; echo " ${FAKE_AVAIL:-700000000000}" ;; *) echo "fs 1 1 ${FAKE_AVAIL:-700000000000} 1% /x" ;; esac
''',
}
FAKE_PY = r'''#!/usr/bin/env bash
cat > /dev/null
echo "CVD=${CUDA_VISIBLE_DEVICES:-none} ARGS=$*" >> "$FK/py_calls.log"
echo 'RESULT_JSON {"fake": true}'
'''


class Env:
    def __init__(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="cl125b_"))
        self.fk = self.tmp / "fk"; self.fk.mkdir()
        self.bin = self.tmp / "bin"; self.bin.mkdir()
        self.evo = self.tmp / "evo"
        self.run = self.evo / "thsxw" / "cl125_transfer"; self.run.mkdir(parents=True)
        self.b = self.evo / "thsxw" / "unitraj_av2_v1"
        h = self.b / "data" / "h5_trainorder" / "train-s02-batch-0001-autobot-full"; h.mkdir(parents=True)
        (h / "0.h5").write_text("x")
        py = self.b / "env/miniforge3/envs/unitraj_cu128/bin/python"; py.parent.mkdir(parents=True)
        py.write_bytes(FAKE_PY.encode())
        (self.run / "STATUS").write_text("DONE\n")
        (self.run / "verify.txt").write_text("".join(f"f{i}: OK\n" for i in range(40)))
        for n, body in FAKES.items():
            (self.bin / n).write_bytes(("#!/usr/bin/env bash\n" + body).encode())
        self.env = dict(os.environ); self.env["FK"] = posix(self.fk)

    def script(self, mutate=None):
        text = (TOOL / "bench_241.sh").read_text(encoding="utf-8")
        a, rest = text.split("# --- header (local tests replace only this block) ---\n", 1)
        _, b = rest.split("# --- end header ---\n", 1)
        hdr = f"EVO={posix(self.evo)}\nRUN={posix(self.run)}\nB={posix(self.b)}\n"
        body = b if mutate is None else mutate(b)
        return (f'export PATH="{posix(self.bin)}:$PATH"\n' + a + "# --- header (local tests replace only this block) ---\n"
                + hdr + "# --- end header ---\n" + body)

    def go(self, mutate=None, **fake):
        env = dict(self.env); env.update({k: str(v) for k, v in fake.items()})
        p = subprocess.run([BASH, "--noprofile", "--norc", "-s"], input=self.script(mutate).encode(), capture_output=True, env=env, timeout=300)
        return p.stdout.decode(errors="replace"), p.stderr.decode(errors="replace")

    def calls(self):
        f = self.fk / "py_calls.log"
        return f.read_text().splitlines() if f.exists() else []


class BenchTests(unittest.TestCase):
    def test_generated_script_is_current(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("mk", TOOL / "make_bench_241.py")
        before = (TOOL / "bench_241.sh").read_bytes()
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.main()
        self.assertEqual(before, (TOOL / "bench_241.sh").read_bytes())

    def test_full_run_gpu_idle(self):
        e = Env(); out, err = e.go()
        self.assertIn("=== end", out, out + err)
        self.assertIn("inputs_sha_ok=yes", out)
        c = e.calls()
        self.assertEqual(len(c), 5, c)
        self.assertIn("CVD=none", c[0]); self.assertIn("bench_241.py", c[0]); self.assertIn(" 4096 ", c[0])
        for line, order in zip(c[1:], ["file", "seed2", "seed2", "file"]):
            self.assertIn("CVD=" + UUID1, line); self.assertIn(f" 124 {order} ", line)
        bench = e.run / "bench"
        for n, want in [("seed2_s4_manifest.jsonl", "5728b4bcf89553da706a7f347364e90daa7b579e0b4911299d5ec61d00296d96"),
                        ("seed1_s1_139_manifest.jsonl", "1c2aa9ebd9991d8bdc5cea4df556bf4e0914eaa8ae53f98d73d31c986018aae0")]:
            self.assertEqual(hashlib.sha256((bench / n).read_bytes()).hexdigest(), want)
        self.assertEqual((bench / "bench_241.py").read_bytes(), (TOOL / "bench_src/bench_241.py").read_bytes())
        self.assertEqual((bench / "speed_241.py").read_bytes(), (TOOL / "bench_src/speed_241.py").read_bytes())

    def test_gpu1_busy_memory_skips_b2(self):
        e = Env(); out, _ = e.go(FAKE_GPU1_USED=5000)
        self.assertIn("SKIP B2: GPU1 not idle", out); self.assertIn("=== end", out)
        self.assertEqual(len(e.calls()), 1)

    def test_gpu1_busy_apps_skips_b2(self):
        e = Env(); out, _ = e.go(FAKE_GPU1_APPS=1)
        self.assertIn("SKIP B2: GPU1 not idle", out); self.assertEqual(len(e.calls()), 1)

    def test_reverse_control(self):
        e = Env()
        t = 'echo "--- fincore before"; fincore "$H" < /dev/null 2>&1\n'
        def mut(b):
            self.assertEqual(b.count(t), 1)
            return b.replace(t, 'echo "--- fincore before"; fincore "$H" 2>&1\n')
        out, _ = e.go(mutate=mut)
        self.assertNotIn("=== end", out); self.assertEqual(e.calls(), [])

    def _stop(self, e, msg, **fake):
        out, _ = e.go(**fake)
        self.assertIn("STOP: ", out); self.assertIn(msg, out); self.assertIn("=== end", out)
        self.assertEqual(e.calls(), [])
        return out

    def test_stop_not_done(self):
        e = Env(); (e.run / "STATUS").write_text("RUNNING\n"); self._stop(e, "not DONE"); self.assertFalse((e.run / "bench").exists())

    def test_stop_verify(self):
        e = Env(); (e.run / "verify.txt").write_text("a: OK\n"); self._stop(e, "40/40"); self.assertFalse((e.run / "bench").exists())

    def test_stop_bench_exists(self):
        e = Env(); (e.run / "bench").mkdir(); self._stop(e, "already exists")

    def test_stop_size(self):
        e = Env(); self._stop(e, "size", FAKE_H5_SIZE=5); self.assertFalse((e.run / "bench").exists())

    def test_stop_space(self):
        e = Env(); self._stop(e, "below", FAKE_AVAIL=99999999999); self.assertFalse((e.run / "bench").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
