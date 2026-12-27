"""Reading only: the three readings move_s08.py makes, from the real servers, and what the formula says now. Reserves nothing, sends nothing.   usage: python -I -B read_once.py MOVE_CONF.json NEW_FOLDER"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import move_count as M
import move_s08 as V
m = V.Mover(json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]))
t = {h: m.read(h) for h in ("241", "133", "139")}
print("RUN08", m.run08(t["241"]))
p = {h: M.parse(x) for h, x in t.items()}
print("LINES", {h: {k: len(v) for k, v in x.items()} for h, x in p.items()})
print("SPEED 133", M.speed(p["133"]), "139", M.speed(p["139"]), "TABLE_SHA equal", m.c["table_sha"] in t["139"])
print("MOVE_COUNT %d | %s" % M.main(p["241"], p["133"], p["139"]))
