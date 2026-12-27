from pathlib import Path
r = Path("../cl1189_run/read_241_w2.sh").read_text(encoding="utf-8")
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
r = rep(r, "SINCE=2026-12-14T14:18", "SINCE=2026-12-14T14:49")
r = rep(r, "pos06/rows.log pos06/pad3_job.log; do", "pos06/rows.log pos06/pad3_job.log pos06/zero_g0.log pos06/release_g1.log s08/wait.log s08/run_s08/queue.log; do [ -f $R/$f ] || continue")
r = rep(r, "W3_(END|STOP)|", "W3_(END|STOP|RUN)|G0_(HOLD|STARTED|DONE|STOP)|RG_(RELEASED|STOP)| W_|S08_|")
r = rep(r, "$R/run_s06/logs/06_seg_*[0-9].log $R/pos06", "$R/run_s06/logs/06_seg_*[0-9].log $R/run_s06_gpu0/logs/06_seg_*[0-9].log $R/pos06")
Path("read_241_w3.sh").write_bytes(r.encode())
w = Path("../cl1189_run/watch_cl1189.sh").read_text(encoding="utf-8")
w = w.replace("cl1189_run/read_241_w2.sh", "cl1190_run/read_241_w3.sh").replace("cl1189_run/records", "cl1190_run/records").replace("watch_cl1189", "watch_cl1190").replace("2026-12-14T14:14", "2026-12-14T14:40")
a = w.index("end=$(grep -E '^EV "); b = w.index("$f); fi; nap 20", a)
w = w[:a] + '''end=$(grep -E '^EV .*(ZQ_STOP|PQ_STOP|W3_(END|STOP)|G0_STOP|RG_STOP|ZERO_CHECK_FAILED|SPACE_LOW|STOP_ALL|ZQ_STEP_END 06_order|W_(REFUSED|LIMIT|NOT)|S08_CHECK)|NOT_FOUND|CAUSE_(UNKNOWN|REFUSED)' $f | grep -v 'did not let the next step start'; awk '/^TWIN .*last 25 min/{t=$(NF-1)" "$NF; if (t > "12-15 05:00") print "TWIN_LATE", $0}' ''' + w[b:]
w = w.replace("# CL1182: also", "# CL1190: the expected ends of 241g0 and 241g1 by their waiting limit do not end it; a twin extrapolated later than 12-15 05:00 does. CL1182: also")
Path("watch_cl1190.sh").write_bytes(w.encode())
