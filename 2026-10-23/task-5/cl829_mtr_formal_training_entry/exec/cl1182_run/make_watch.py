from pathlib import Path
s = Path("../cl1172_pos06/watch_cl1172.sh").read_text(encoding="utf-8")
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
r("end=$(grep -E 'ZQ_ROW_DONE order|Q_run_s06 .*ZQ_STOP |PQ_STOP|PQ_DONE rows|Q_run_s06 .*ZQ_STEP_END 06_order_certificate' $f)",
  "end=$(grep -E '^(Q_|POS )' $f | awk '$2>=\"2026-12-14T13:27\"' | grep -E 'ZQ_STOP|PQ_STOP|PQ_DONE rows|ZQ_SPACE_LOW|ZERO_CHECK_FAILED|ZQ_STEP_END 06_order_certificate|ZQ_NO_ROW|ZQ_DONE')")
r('"2026-12-14T11:55:42"', '"2026-12-14T13:27"')
r("# usage: watch_cl1172.sh", "# CL1182: also the zero instances of 241 (a stop, the end of 241g0 by its waiting limit) and the eight rows.\n# usage: watch_cl1182.sh")
s = s.replace("$W/records/w_", "$X/cl1182_run/records/w_")
Path("watch_cl1182.sh").write_bytes(s.encode())
