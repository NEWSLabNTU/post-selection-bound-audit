"""Draft fix (noise_share.py not yet run or sent): noise_curve.py reads argv[3] as the seed at import, so the ledger folder goes last;
a window that has one kind's line already (stopped between two lines) computes only the missing kind."""
p = "noise_share.py"
t = open(p, encoding="utf-8").read()
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub("RUNTIME SEG_DIR LEDGER_DIR SEED SET AMP_M LO HI STOP_FILE [synthetic]", "RUNTIME SEG_DIR SEED SET AMP_M LO HI STOP_FILE LEDGER_DIR [synthetic]")
sub("runtime, seg, ledgers, seed, name, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]",
    "runtime, seg, seed, name, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]")
sub("lo, hi, stop_file = int(sys.argv[7]), int(sys.argv[8]), Path(sys.argv[9])", "lo, hi, stop_file, ledgers = int(sys.argv[6]), int(sys.argv[7]), Path(sys.argv[8]), Path(sys.argv[9])")
sub("            if kind not in r.needed(item, kinds):\n", "            if kind not in r.needed(item, kinds) - done.get(meta[\"window_id\"], set()):\n")
open(p, "w", encoding="utf-8", newline="\n").write(t)
