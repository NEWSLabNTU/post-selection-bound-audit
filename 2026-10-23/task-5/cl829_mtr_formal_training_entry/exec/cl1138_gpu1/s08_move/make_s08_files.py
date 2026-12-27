"""Writes the seed-08 versions of three approved files of 06 by literal replacement, so that a diff shows everything that differs; every old text must occur exactly as often as stated.
usage: python -I -B make_s08_files.py OUT_DIR      -> wait_241_s08.py (from wait_241.py), run_241_s08.sh (from run_241.sh), prepare_tree_s08.py (from prepare_tree.py)"""
import sys
from pathlib import Path

X, O = Path(__file__).resolve().parent.parent, Path(sys.argv[1])


def edit(src, dst, pairs):
    t = (X / src).read_bytes().decode()
    for old, new, times in pairs:
        assert t.count(old) == times, (src, t.count(old), old[:80])
        t = t.replace(old, new)
    (O / dst).write_bytes(t.encode())


edit("wait_241.py", "wait_241_s08.py", [
    ('''"""CL1138 (supplement 02 to CL1124, CL1132, CL1123): waits on 241 until the Wayformer WOMD seed-07 noise chain on GPU1 is over, then starts run_241.sh
once, in tmux. Not to be armed before its digest is approved. usage: /usr/bin/python3 -I -B wait_241.py          (in tmux, by arm_241.sh)''',
     '''"""CL1154 section 2: waits on 241 until the run of seed 06 on GPU1 (run_241.sh, CL1138) is over, then starts run_241_s08.sh once, in tmux: the 32-window zero check
of seed 08, and only then rows. wait_241.py with other literals and condition 1. Not to be armed before its digest is approved.
usage: /usr/bin/python3 -I -B wait_241_s08.py          (in tmux, by arm_241_s08.sh)''', 1),
    ('''  1 the chain is over: its waiter wrote EXIT.json with status "completed" (code_p7g/waiter.py line 234, its last statement; written after the last segment
    was sealed), and no process of the chain or of its re-arm program is alive. Status "failed" does not count: the re-arm program may move the folder
    aside and go on, so this program keeps waiting and says so.''',
     '''  1 the run of seed 06 is over: run_s06/queue.log has the line "RUN_241_END rc 0" (the last line of run_241.sh) and its tmux session is gone. Another
    exit code: refused, this program ends and nothing is started.''', 1),
    ('ROOT = "/home/thsxw/mtr_formal_241/cl1138_gpu1"', 'ROOT = "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08"', 1),
    ('''    CHAIN_EXIT = "/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/EXIT.json"
    CHAIN_WORDS = ("wf_p7_cl1020/waiter_s07_later", "wf_p7_cl1020/s07_rearm_chain")   # in the command line of every program of the chain
''', '''    LOG06 = "/home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06/queue.log"
    SESSION06 = "mtr06_gpu1_run"
''', 1),
    ("NEED_BYTES = 400_000_000_000   # the products of seed 06 are about 105 GB; the rest stays for others", "NEED_BYTES = 400_000_000_000   # eight segments are about 105 GB; the rest stays for others", 1),
    ("LIMIT_S = 54_000            # 15 h from arming. Basis: at 23:08 on 12-13 the chain had 27,195.8 s left at seed 06's measured durations (CL1121 ESTIMATE.txt); twice that",
     "LIMIT_S = 28_800            # 8 h from arming. Basis: armed after 10:00 on 12-14 at the earliest; the latest end of 06 in the delivered queue table is 15:51, 5.9 h later", 1),
    ('SESSION = "mtr06_gpu1_run"\n    CONFIRM_S', 'SESSION = "mtr08_gpu1_run"\n    CONFIRM_S', 1),
    ('''    def commands(self):
        out = []
        for p in Path("/proc").glob("[0-9]*/cmdline"):
            try:
                out.append(p.read_bytes().replace(b"\\0", b" ").decode(errors="replace"))
            except OSError:
                pass
        return out

    def session_exists(self):
        return subprocess.run(["tmux", "has-session", "-t", "=" + self.SESSION], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
''', '''    def session_exists(self, name=None):
        return subprocess.run(["tmux", "has-session", "-t", "=" + (name or self.SESSION)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0

    def run06(self):
        """"rc N" of the end line of seed 06, or why there is none."""
        try:
            text = Path(self.LOG06).read_text(errors="replace")
        except FileNotFoundError:
            return "not started"
        end = [x.split(" ")[2] for x in text.splitlines() if x.startswith("RUN_241_END rc ")]
        return "rc " + end[-1] if end else "running"
''', 1),
    ('''            try:
                seen["chain"] = json.loads(Path(self.CHAIN_EXIT).read_bytes())["status"]
            except FileNotFoundError:
                seen["chain"] = "no EXIT.json"
            seen["chain_programs"] = sum(any(w in c for w in self.CHAIN_WORDS) for c in self.commands())
''', '''            seen["run06"], seen["session06"] = self.run06(), self.session_exists(self.SESSION06)
''', 1),
    ('for n in ("run_s06", "out")', 'for n in ("run_s08", "out")', 1),
    ('''        if seen["chain"] != "completed":
            return "the Wayformer 07 chain is not over (%s)" % seen["chain"], seen
        if seen["chain_programs"]:
            return "a program of the Wayformer 07 chain is still alive", seen
''', '''        if seen["run06"].startswith("rc ") and seen["run06"] != "rc 0":
            return "refused: seed 06 ended with " + seen["run06"], seen
        if seen["run06"] != "rc 0" or seen["session06"]:
            return "seed 06 is not over (%s)" % seen["run06"], seen
''', 1),
    ('"bash run_241.sh"', '"bash run_241_s08.sh"', 1), ('self.root / "run_s06/queue.log"', 'self.root / "run_s08/queue.log"', 1),
    ('"need_mib", self.NEED_MIB, "chain", self.CHAIN_EXIT)', '"need_mib", self.NEED_MIB, "after", self.LOG06)', 1)])
edit("run_241.sh", "run_241_s08.sh", [
    ('''# CL1138, started by wait_241.py in tmux: seed 06 on 241 GPU1. Check of this card (H-1), formal order ledger, check of this card (H-2), certificate twin,
# then arms V and R of the eight zero segments (zero_queue.py, the program of 133 and 139; its table here is TABLE_241.txt). One stream of output: the
# terminal, with a copy in run_s06/queue.log. No labels, no scoring; sends no signal, deletes nothing.''',
     '''# CL1154 section 2, started by wait_241_s08.py in tmux: zero segments of seed 08 on 241 GPU1. s08_run.py: the 32-window check of this card for 08 (H-1), then it
# waits for the rows reserved on 139, then arms V and R of these rows only (zero_queue.py, the program of 133 and 139). One stream of output: the
# terminal, with a copy in run_s08/queue.log. No labels, no scoring; sends no signal, deletes nothing.''', 1),
    ("R=/home/thsxw/mtr_formal_241/cl1138_gpu1\n", "R=/home/thsxw/mtr_formal_241/cl1138_gpu1/s08\n", 1), ('mkdir "$R/run_s06" "$R/out"', 'mkdir "$R/run_s08" "$R/out"', 1),
    ('cp claim_row.py "$R/run_s06/claim_row.py"; cp TABLE_241.txt "$R/run_s06/TABLE.txt"\n/usr/bin/python3 -I -B zero_queue.py 241 CONFIG_241.json 2>&1 | tee "$R/run_s06/queue.log"',
     'cp claim_row.py "$R/run_s08/claim_row.py"\n/usr/bin/python3 -I -B s08_run.py CONFIG_241_S08.json 2>&1 | tee "$R/run_s08/queue.log"', 1),
    ('echo "RUN_241_END rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$R/run_s06/queue.log"', 'echo "RUN_241_S08_END rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$R/run_s08/queue.log"', 1)])
edit("prepare_tree.py", "prepare_tree_s08.py", [
    ("(CL1138, preparation): builds cl1138_gpu1/rt06,", "(CL1154 section 2, preparation): builds cl1138_gpu1/s08/rt08,", 1), ("seed 06's own environment, and the reference lists.   usage: /usr/bin/python3 -I -B prepare_tree.py ROOT     (ROOT/pkg is unpacked, ROOT/rt06 must not exist)",
     "seed 08's own checkpoint and configuration and the environment both seeds are bound to, and the reference list.\nusage: /usr/bin/python3 -I -B prepare_tree_s08.py ROOT     (ROOT/pkg is unpacked, ROOT/ref_formal holds the 32 formal shards sent from 139, ROOT/rt08 must not exist)", 1),
    ("REC = M / \"throughput06_20261206\", M / \"evo_nas_cuda_recovery16\"", "REC = M / \"throughput06_20261206\", M / \"evo_nas_s08_a0004\"", 1),
    ("runs/cl829-mtr-womd-s20261006-a0016/checkpoints/epoch=040-bc48603ed12b14ec1.ckpt", "runs/cl829-mtr-womd-s20261008-a0004/checkpoints/epoch=040-bc75ecbce4eb34e50.ckpt", 1),
    ('FORMAL = T / "production_s06_gpu0_20261209/formal"', 'FORMAL = ROOT / "ref_formal"', 1),
    ("efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548", "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b", 1),
    ("37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9", "372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6", 1),
    ("808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87", "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55", 1),
    ("MTR_WOMD_S20261006_NAS.json", "MTR_WOMD_S20261008_NAS.json", 2), ('== "cl829-mtr-womd-s20261006"', '== "cl829-mtr-womd-s20261008"', 1), ('rt = ROOT / "rt06"', 'rt = ROOT / "rt08"', 1),
    ("config_s06_a0016.json", "config_s08_a0004.json", 1), ('ROOT / "pkg/tools06"', 'ROOT / "pkg/tools08"', 1), ("this copy was checked on 241 for CL1138", "this copy was checked on 241 for CL1154", 1),
    ('led = (FORMAL / "LEDGER.jsonl").read_bytes()', 'led = (ROOT / "pkg/formal_LEDGER_s08.jsonl").read_bytes()', 1)])
print("FILES_OK")
