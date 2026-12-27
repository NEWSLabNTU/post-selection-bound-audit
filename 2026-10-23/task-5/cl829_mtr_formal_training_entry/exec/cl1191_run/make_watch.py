"""The watch of CL1190 with the logs of CL1191 in it. usage: python -I -B make_watch.py"""
from pathlib import Path
def rep(s, a, b): assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
r = Path("../cl1190_run/read_241_w3.sh").read_text(encoding="utf-8")
r = rep(r, "SINCE=2026-12-14T14:49", "SINCE=2026-12-14T17:49"); r = rep(r, "pos06/release_g1.log s08/wait.log", "pos06/release_g1.log pos06/last_row.log pos06/pad_r2_job.log s08_share/share.log s08/wait.log")
r = rep(r, "RG_(RELEASED|STOP)|", "RG_(RELEASED|STOP)|LR_(TAKEN|GO|STARTED|STOP|END)|W4_(RUN|END|STOP|LEFT)|SH_(ROWS|FAILED|END|LIMIT)|"); Path("read_241_w4.sh").write_bytes(r.encode())
w = Path("../cl1190_run/watch_cl1190.sh").read_text(encoding="utf-8").replace("cl1190_run/read_241_w3.sh", "cl1191_run/read_241_w4.sh").replace("cl1190_run/records", "cl1191_run/records").replace("watch_cl1190", "watch_cl1191")
w = rep(w, "W3_(END|STOP)|G0_STOP|RG_STOP|", "W3_(END|STOP)|W4_(END|STOP)|G0_STOP|RG_STOP|LR_(STOP|END)|SH_LIMIT|"); Path("watch_cl1191.sh").write_bytes(w.encode()); print(w)
