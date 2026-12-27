"""watch_share_r3.sh from r2: 139 every second turn; also reports a queue that waits for a free card (SQ_WAIT card); MODE own139 ends when 139 has computed its
first own segment (its speed is then measured and the end of the 80 rows can be given more exactly)."""
from pathlib import Path
D = Path(__file__).resolve().parent; t = (D / "watch_share_r2.sh").read_text(encoding="utf-8")
def sub(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
sub("$((k % 3)) = 1", "$((k % 2)) = 1"); sub("139 every third time", "139 every second time"); sub("usage: watch_share_r2.sh MODE(curve|end)", "usage: watch_share_r3.sh MODE(curve|own139|end)")
sub("""news() { grep '^FLAG ' $f |""", """news() { grep -E '^FLAG |^Q .* SQ_WAIT card' $f |""")
sub("""      echo "ok $h""", """      [ "$MODE" = own139 ] && [ $h = 139 ] && grep -qE ' SQ_COMPUTED own ' $f && { echo "WATCH_END first own segment of 139 $f"; grep -E ' SQ_(COMPUTED|ZERO|TURN)' $f | tail -n 5; exit; }
      echo "ok $h""")
(D / "watch_share_r3.sh").open("x", encoding="utf-8", newline="\n").write(t)
