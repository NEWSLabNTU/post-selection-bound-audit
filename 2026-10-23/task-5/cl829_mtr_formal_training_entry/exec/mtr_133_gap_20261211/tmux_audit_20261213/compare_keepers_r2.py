# Before and after the move, from the saved records: the tmux windows with their first process, and who keeps each working process alive. r2: counts by command line only; the queue pattern allows the trailing blank of ps.
import re
from pathlib import Path
R = Path(__file__).resolve().parent.parent / "records"
WORK = re.compile(r"production_s0|noise_|_queue_r\d|pull_139|trig_s08|space_gate|nas_put|share_queue|reg_queue|curve_queue|run_s08|observe_r1")
def read(n):
    t = (R / n).read_text(encoding="utf-8", errors="replace").splitlines()
    w = dict(re.match(r"W (\S+) pane_pid (\d+)", l).groups() for l in t if l.startswith("W "))
    p = [(re.match(r"P (\S+) pid (\d+)", l).groups(), l.split(" | ", 1)[-1], l) for l in t if l.startswith("P ")]
    return w, p
for h in ("139", "133"):
    (wb, pb), (wa, pa) = read("ssh%s_74_whokeeps_before.txt" % h), read("ssh%s_79_whokeeps_after.txt" % h); mine = "cl1017_t%s:" % h
    gone = [k for k in wb if wa.get(k) != wb[k]]; new = [k for k in wa if k not in wb]
    print(h, "own windows before", sum(k.startswith(mine) for k in wb), "after", sum(k.startswith(mine) for k in wa), "changed or gone", len(gone), "new", " ".join(sorted(new)))
    for tag, p in (("before", pb), ("after", pa)):
        work = [x for x in p if WORK.search(x[1]) and not x[1].startswith("tmux ")]; ks = {}
        for (k, _), _, _ in work: ks[k] = ks.get(k, 0) + 1
        print(h, tag, "working processes", len(work), "kept by", ks, "| processes under sshd", sum(x[0][0] == "sshd" for x in p), [x[1][:22] for x in p if x[0][0] == "sshd"])
    run = re.compile(r"production_s08\.py|noise_reg\.py|share_queue_r1\.sh \d+\s*$|noise_queue_r1\.sh \d+\s*$")
    b = {x[0][1] for x in pb if run.search(x[1]) and not x[1].startswith("sh -c")}; a = {x[0][1] for x in pa}
    print(h, "card and queue processes before", sorted(b), "still the same after", b <= a)
t = (R / "ssh241_76_whokeeps_before.txt").read_text(encoding="utf-8", errors="replace").splitlines()
own = [l for l in t if l.startswith("P ") and re.search(r"MTR|cl1017|thsxw_mtr|run_three_seeds|production_s0[678]|noise_(reg|curve|s0)", l.split(" | ", 1)[-1])]
print("241 working processes of this line", len(own))
