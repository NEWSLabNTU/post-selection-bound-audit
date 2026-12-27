D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135; R=$D/reh
date -Iseconds
get() { echo "FILE $1 $(sha256sum "$2" | cut -c1-64) $(base64 -w0 "$2")"; }
for f in chain.log pre_b.log config_reh.json pre_b_r2.log pre_b_r2.rc diag_p2.log pre_b_r2/PREFLIGHT_B.json pre_b_r2/root/run/EVENTS.jsonl; do get $f $D/$f; done
for f in $R/formal_launch/*; do get launch/$(basename $f) $f; done
get RELEASE.json $R/formal_release/RELEASE.json
get ACCESS_LOG_WOMD_MULTI.jsonl $R/formal/ACCESS_LOG_WOMD_MULTI.jsonl
for f in DONE.json STOP.json EVENTS.jsonl ACCESS_20261212.jsonl; do [ -f $R/formal/root/run/$f ] && get run/$f $R/formal/root/run/$f; done
echo "== server files"; cd $D && find . -type f -printf '%m %s %P\n' | LC_ALL=C sort -k3
echo "== mine still running"; ps -u thsxw -o pid,lstart,args | grep "cl1005_multiobj" | grep -v grep | cut -c1-160
ls -d /home/thsxw/cl131/cl1005_multiobj/womd/formal* 2>&1
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4 && sha256sum wmo_*.py wmo_sandbox.sh cl1005_core.py env.sh
