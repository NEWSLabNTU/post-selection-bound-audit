"""CL125 part A local tests (no network).
The remote scripts are run with Git Bash exactly as the runner sends them ("bash --noprofile --norc -s" reading the
script on stdin). Every fake command drains its stdin first (a "fake ssh that reads empty stdin"), so a subcommand
without -n / < /dev/null would swallow the rest of the script and the end marker would never be printed.
Only the header block between the "# --- header" markers is replaced (paths into a temp dir).
"""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOL = ROOT / "tool"
BASH = r"C:\Program Files\Git\bin\bash.exe"
sys.path.insert(0, str(TOOL))
import run_cl125  # noqa: E402

ROOTS = [l.split()[1].split("/")[0] for l in (TOOL / "expected_h5.sha256").read_text().splitlines()][::2]


def posix(p):
    s = str(p).replace("\\", "/")
    if re.match(r"^[A-Za-z]:/", s):
        s = "/" + s[0].lower() + s[2:]
    return s


FAKES = {
    # each fake drains stdin first
    "nvidia-smi": 'cat > /dev/null\necho "fake-gpu 1, 00000000:04:00.0, 21 MiB"\n',
    "ssh": r'''cat > /dev/null
echo "$*" >> "$FK/ssh_calls.log"
case "$*" in
  *" hostname") echo "${FAKE_H139:-newslab-server139}" ;;
  *"cat "*STATUS*) echo "${FAKE_ST139:-DONE}"; echo "===VERIFY"; n=0; while read -r h f; do n=$((n+1)); [ $n -le ${FAKE_VOK:-40} ] && echo "$f: OK"; done < "$FK/expected"; [ ${FAKE_VOK:-40} -lt 40 ] && echo "x: FAILED" ;;
esac
exit 0
''',
    "df": r'''cat > /dev/null
a=$(cat "$FK/avail")
case "$*" in
  *--output=avail*) echo " Avail"; echo " $a" ;;
  *) echo "Filesystem 1B-blocks Used Available Use% Mounted on"; echo "/dev/fake 1 1 $a 1% $3" ;;
esac
''',
    "setsid": 'exec "$@"\n',
    "ionice": 'shift 1; exec "$@"\n',
    "sleep": 'cat > /dev/null\n/usr/bin/sleep 1\n',
    "ps": 'cat > /dev/null\necho "  PID  PGID   SID  ELAPSED STAT CMD"; echo " 4242 4242 4242 00:10 Ss bash /x/job.sh"\n',
    "rsync": r'''cat > /dev/null
echo "$*" >> "$FK/rsync_calls.log"
src="${@: -2:1}"; dst="${@: -1}"
case "$src" in *"${FAKE_RSYNC_FAIL_ON:-NEVER}"*) echo "rsync error" ; exit 23 ;; esac
mkdir -p "$dst"; echo h5 > "$dst/0.h5"; echo pkl > "$dst/file_list.pkl"
a=$(cat "$FK/avail"); echo $((a - ${FAKE_RSYNC_USE:-0})) > "$FK/avail"
echo "Number of files: 2"
''',
    "sha256sum": r'''if [ "$1" = "-c" ]; then cat > /dev/null; while read -r h f; do echo "$f: ${FAKE_SHA_RESULT:-OK}"; done < "$2"; [ "${FAKE_SHA_RESULT:-OK}" = OK ]; exit; fi
cat > /dev/null; exec /usr/bin/sha256sum "$@"
''',
}


class Env:
    def __init__(self, avail=600_000_000_000):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="cl125a_"))
        self.fk = self.tmp / "fk"; self.fk.mkdir()
        self.bin = self.tmp / "bin"; self.bin.mkdir()
        self.evo = self.tmp / "evo"; (self.evo / "thsxw").mkdir(parents=True)
        self.run = self.evo / "thsxw" / "cl125_transfer"
        self.dest = self.evo / "thsxw" / "unitraj_av2_v1"
        self.h5 = self.dest / "data" / "h5_trainorder"
        (self.h5 / ROOTS[0]).mkdir(parents=True)
        (self.h5 / ROOTS[0] / "0.h5").write_text("h5")
        (self.h5 / ROOTS[0] / "file_list.pkl").write_text("pkl")
        (self.h5 / ROOTS[1]).mkdir(parents=True)
        (self.h5 / ROOTS[1] / "0.h5").write_text("partial")
        self.key = self.tmp / "id_pull139"; self.key.write_text("k")
        shutil.copy(TOOL / "expected_h5.sha256", self.fk / "expected")
        (self.fk / "avail").write_text(str(avail))
        for n, body in FAKES.items():
            p = self.bin / n
            p.write_bytes(("#!/usr/bin/env bash\n" + body).encode())
        self.env = dict(os.environ)
        self.env["FK"] = posix(self.fk)

    def script(self, name, mutate=None):
        text = (TOOL / name).read_text(encoding="utf-8")
        a, rest = text.split("# --- header (local tests replace only this block) ---\n", 1)
        _, b = rest.split("# --- end header ---\n", 1)
        hdr = (f"EVO={posix(self.evo)}\nRUN={posix(self.run)}\nDEST={posix(self.dest)}\n")
        if name == "launch_241.sh":
            hdr += f"KEY={posix(self.key)}\nSRC_RUN=/mnt/wd/thsxw/cl118_transfer\n"
        body = b if mutate is None else mutate(b)
        s = a + "# --- header (local tests replace only this block) ---\n" + hdr + "# --- end header ---\n" + body
        return f'export PATH="{posix(self.bin)}:$PATH"\n' + s

    def run_script(self, name, mutate=None, **fake):
        env = dict(self.env); env.update({k: str(v) for k, v in fake.items()})
        p = subprocess.run([BASH, "--noprofile", "--norc", "-s"], input=self.script(name, mutate).encode(),
                           capture_output=True, env=env, timeout=120)
        return p.stdout.decode(errors="replace"), p.stderr.decode(errors="replace")

    def wait_status(self, timeout=400):
        t0 = time.time()
        while time.time() - t0 < timeout:
            st = self.run / "STATUS"
            if st.exists():
                s = st.read_text().strip()
                if s != "RUNNING":
                    if s == "DONE":  # stat is written right after DONE
                        for _ in range(50):
                            ev = (self.run / "events.log").read_text()
                            if "STAT rc=" in ev:
                                break
                            time.sleep(0.2)
                    return s
            time.sleep(0.5)
        return None


class LaunchTests(unittest.TestCase):
    def test_header_split_leaves_body_identical(self):
        e = Env()
        real = (TOOL / "launch_241.sh").read_text(encoding="utf-8")
        test = e.script("launch_241.sh").split("\n", 1)[1]
        self.assertEqual(real.split("# --- end header ---\n", 1)[1], test.split("# --- end header ---\n", 1)[1])

    def test_full_run_reaches_end_marker_and_done(self):
        e = Env()
        out, err = e.run_script("launch_241.sh", FAKE_RSYNC_USE=1)
        self.assertIn("=== end", out, out + err)
        self.assertNotIn("STOP", out)
        self.assertIn("launched_pid=", out)
        self.assertIn("status139=DONE verify_lines=40 verify_ok=40", out)
        self.assertEqual(e.wait_status(), "DONE")
        calls = (e.fk / "rsync_calls.log").read_text().splitlines()
        self.assertEqual(len(calls), 19)
        for c, r in zip(calls, ROOTS[1:]):
            self.assertIn("-a --partial --stats -e ssh -i " + posix(e.key) +
                          " -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10", c)
            self.assertIn(f"thsxw@10.4.42.139:/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder/{r}/ ", c)
            self.assertTrue(c.endswith(f"{posix(e.h5)}/{r}/"), c)
        self.assertNotIn(ROOTS[0], "\n".join(calls))  # 0001 untouched
        self.assertEqual(len((e.run / "verify.txt").read_text().splitlines()), 40)
        self.assertEqual(len((e.run / "h5_stat_241.txt").read_text().splitlines()), 40)
        ev = (e.run / "events.log").read_text()
        self.assertIn("VERIFY end rc=0 ok=40", ev)
        self.assertIn("STAT rc=0 lines=40", ev)
        ssh = (e.fk / "ssh_calls.log").read_text()
        self.assertIn("-n -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=15 -i " + posix(e.key) + " thsxw@10.4.42.139 hostname", ssh)

    def test_reverse_control_missing_devnull_loses_end_marker(self):
        e = Env()
        target = 'thsxw@10.4.42.139 hostname < /dev/null 2>&1)'
        def mut(b):
            self.assertEqual(b.count(target), 1)
            return b.replace(target, 'thsxw@10.4.42.139 hostname 2>&1)')
        out, err = e.run_script("launch_241.sh", mutate=mut)
        self.assertNotIn("=== end", out)
        self.assertFalse(e.run.exists())

    def test_reverse_control_status_script(self):
        e = Env()
        out, _ = e.run_script("status_241.sh")
        self.assertIn("=== end", out)
        def mut(b):
            t = 'nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv < /dev/null 2>&1'
            self.assertEqual(b.count(t), 1)
            return b.replace(t, t.replace(" < /dev/null", ""))
        out, _ = e.run_script("status_241.sh", mutate=mut)
        self.assertNotIn("=== end", out)

    def _stop(self, e, msg, **fake):
        out, err = e.run_script("launch_241.sh", **fake)
        self.assertIn("STOP: ", out, out + err)
        self.assertIn(msg, out)
        self.assertIn("=== end", out)
        self.assertNotIn("launched_pid", out)
        self.assertFalse((e.fk / "rsync_calls.log").exists())
        return out

    def test_stop_run_dir_exists(self):
        e = Env(); e.run.mkdir()
        self._stop(e, "already exists")
        self.assertEqual(list(e.run.iterdir()), [])

    def test_stop_key_missing(self):
        e = Env(); e.key.unlink()
        self._stop(e, "missing"); self.assertFalse(e.run.exists())

    def test_stop_wrong_hostname(self):
        e = Env(); self._stop(e, "newslab-server139", FAKE_H139="other"); self.assertFalse(e.run.exists())

    def test_stop_139_not_done(self):
        e = Env(); self._stop(e, "not DONE", FAKE_ST139="RUNNING"); self.assertFalse(e.run.exists())

    def test_stop_139_verify_39(self):
        e = Env(); self._stop(e, "not DONE", FAKE_VOK=39); self.assertFalse(e.run.exists())

    def test_stop_low_space(self):
        e = Env(avail=570_598_864_950); self._stop(e, "not enough space"); self.assertFalse(e.run.exists())

    def test_space_exact_boundary_passes(self):
        e = Env(avail=570_598_864_951)
        out, _ = e.run_script("launch_241.sh")
        self.assertIn("launched_pid=", out)
        self.assertEqual(e.wait_status(), "DONE")

    def test_stop_root_present(self):
        e = Env(); (e.h5 / ROOTS[4]).mkdir()
        self._stop(e, ROOTS[4] + " already exists"); self.assertFalse(e.run.exists())


class JobTests(unittest.TestCase):
    def test_rsync_failure_stops_without_retry(self):
        e = Env()
        out, _ = e.run_script("launch_241.sh", FAKE_RSYNC_FAIL_ON=ROOTS[4])
        self.assertIn("=== end", out)
        self.assertTrue(e.wait_status().startswith("FAILED: rsync rc=23"))
        calls = (e.fk / "rsync_calls.log").read_text().splitlines()
        self.assertEqual(len(calls), 4)  # 0002..0005, no retry, nothing after
        self.assertFalse((e.run / "verify.txt").exists())

    def test_low_space_during_job(self):
        e = Env(avail=600_000_000_000)
        out, _ = e.run_script("launch_241.sh", FAKE_RSYNC_USE=200_000_000_000)
        self.assertIn("=== end", out)
        st = e.wait_status()
        self.assertTrue(st.startswith("FAILED: low space"), st)
        # 600e9 -> 0002 ok (400e9 left) -> 0003 ok (200e9) -> 0004 ok (0) -> 0005 refused
        self.assertEqual(len((e.fk / "rsync_calls.log").read_text().splitlines()), 3)

    def test_verify_failure_no_done(self):
        e = Env()
        out, _ = e.run_script("launch_241.sh", FAKE_SHA_RESULT="FAILED")
        self.assertTrue(e.wait_status().startswith("FAILED: sha256 verify"))
        self.assertFalse((e.run / "h5_stat_241.txt").exists())


class RunnerTests(unittest.TestCase):
    def test_runner_refuses_sha_mismatch_and_unpinned(self):
        tmp = pathlib.Path(tempfile.mkdtemp())
        old = run_cl125.SCRIPTS["status"]
        try:
            run_cl125.SCRIPTS["status"] = (old[0], "0" * 64, old[2])
            self.assertEqual(run_cl125.main(["status", "1"], evidence_root=tmp), 2)
            self.assertFalse((tmp / "status_01").exists())
        finally:
            run_cl125.SCRIPTS["status"] = old
        if run_cl125.SCRIPTS["bench"][1] is None:
            self.assertEqual(run_cl125.main(["bench"], evidence_root=tmp), 2)

    def test_runner_pins_match_and_evidence_not_reused(self):
        for mode in ("launch", "status", "bench"):
            name, sha, _ = run_cl125.SCRIPTS[mode]
            self.assertEqual(hashlib.sha256((TOOL / name).read_bytes()).hexdigest(), sha)
        tmp = pathlib.Path(tempfile.mkdtemp())
        real = run_cl125.subprocess.run
        class P:  # fake completed process
            returncode = 0; stdout = b"x\n=== end\n"; stderr = b""
        run_cl125.subprocess.run = lambda *a, **k: P()
        try:
            self.assertEqual(run_cl125.main(["status", "1"], evidence_root=tmp), 0)
            with self.assertRaises(FileExistsError):
                run_cl125.main(["status", "1"], evidence_root=tmp)
        finally:
            run_cl125.subprocess.run = real


if __name__ == "__main__":
    unittest.main(verbosity=2)
