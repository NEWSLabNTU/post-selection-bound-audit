# watch_gate_r4.sh = watch_gate_r3.sh with the next reading times, new record numbers, and an early end also when the space gate of 133 holds the queue.
from pathlib import Path
H = Path(__file__).resolve().parent; t = (H / "watch_gate_r3.sh").read_text(encoding="utf-8")
for a, b in (('"2026-12-13 08:10:00" "2026-12-13 10:00:00" "2026-12-13 11:30:00"', '"2026-12-13 17:45:00" "2026-12-13 20:30:00" "2026-12-14 08:30:00"'), ("_78_fetch_", "_83_fetch_"),
             ("SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW)' $f", "SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW)|SQ_SPACE_LOW' $f"),
             ("# fetches it on 12-13 at 08:10, 10:00 and 11:30 for the report due at 12:00,", "# r4: fetches it on 12-13 at 17:45 and 20:30 and on 12-14 at 08:30 (CL1023 section 3, CL1037 report r2 section 8),")):
    assert t.count(a) == 1, a; t = t.replace(a, b)
(H / "watch_gate_r4.sh").open("x", encoding="utf-8", newline="\n").write(t); print("WROTE watch_gate_r4.sh")
