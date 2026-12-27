"""CL1166: seed 06 runs on 241 in three work folders since 11:29. Changes of move_count.py, read_move_241.sh and drive_s08.py that read all three; the formula, its numbers and every refusal stay.
usage: python -I -B make_r2.py      (writes the three new files; they must not exist)"""
from pathlib import Path
S = Path("../s08_move")


def change(name, pairs):
    s = (S / name).read_bytes().decode("utf-8")
    for a, b in pairs:
        assert s.count(a) == 1, (name, a)
        s = s.replace(a, b)
    with open(name, "xb") as f:
        f.write(s.encode("utf-8"))


change("read_move_241.sh", [(
    "[ -f $R/s08/wait.log ]",
    "for w in gpu0 gpu1b; do [ -f $R/run_s06_$w/queue.log ] && grep -E ' ZQ_(CLAIMED|NO_ROW|DONE|STOP) |^RUN_241_' $R/run_s06_$w/queue.log | cut -c1-300 | sed \"s/^/ZQ_$w /\"; done\n[ -f $R/s08/wait.log ]")])
change("move_count.py", [
    ("\nA missing number", "\nSeed 06 runs on 241 in three work folders (CL1166): each has its own log, the times of a segment are read in the log of the folder that computed it.\nA missing number"),
    ("{k: [] for k in (\"SQ\", \"ZQ\",", "{k: [] for k in (\"SQ\", \"ZQ\", \"ZQ_gpu0\", \"ZQ_gpu1b\","),
    ("    s = spans(r241[\"ZQ\"])\n", "    s = {k: v for x in (\"ZQ_gpu0\", \"ZQ_gpu1b\", \"ZQ\") for k, v in spans(r241[x]).items()}\n")])
change("drive_s08.py", [
    ("MARGIN_S = 5_400 ", "ORDER_S = 35_000                  # the twin of seed 06 at 5 single actions per second (7.0 measured 11:30 alone on the card, less with the second lane) and its checks\nMARGIN_S = 5_400 "),
    ("    \"\"\"The later of: first claim + WORST_S; and last claim + everything not finished at the slowest measured segment of seed 06 on 241.\"\"\"\n",
     "    \"\"\"Last claim of the row of the twin + ORDER_S when that row is in work (the run that is waited for has gone on at 11:23); else last claim + one row at the slowest measured segment.\"\"\"\n"),
    ("    end, done = at[0][0] + WORST_S, M.spans(zq)\n", "    end, done = at[-1][0] + (ORDER_S if at[-1][1].startswith(\"order\") else WORST_S), M.spans(zq)\n"),
    ("    zq, wait, run, now = line(\"ZQ\"),", "    zq, wait, run, now = since(line(\"ZQ\")),"),
    ("def decide(text):", "def since(zq):\n    \"\"\"The lines after the last end mark that was followed by a new claim: the stop of 07:21 is settled.\"\"\"\n"
     "    k = max([i for i, x in enumerate(zq) if x.startswith(\"RUN_241_END rc \") and any(\" ZQ_CLAIMED \" in y for y in zq[i:])], default=-1)\n    return zq[k + 1:]\n\n\ndef decide(text):")])
print("written")
