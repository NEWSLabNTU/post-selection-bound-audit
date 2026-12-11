N=/home/thsxw/cl131/cl449_blindfit; O=$N/evidence_v2
date -Iseconds; uptime | sed 's/.*load/load/'
ls $O; for f in unittest static strace obs; do echo "$f rc=$(cat $O/$f.rc 2>/dev/null)"; done
tail -3 $O/unittest.log; cat $O/static.log; cat $O/strace.log | tail -5
ls $O/fixtures 2>/dev/null | grep OBS_
