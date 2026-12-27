D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05; R=$D/reh
date -Iseconds
get() { echo "FILE $1 $(sha256sum "$2" | cut -c1-64) $(base64 -w0 "$2")"; }
cd $D || exit 3
for f in chain.log NOT_STARTED_reh.json NOT_STARTED_while.json NOT_STARTED_after.json block_r3.txt block_r2.txt t_block_r3/formal_host.log t_block_r2/formal_host.log t_term/formal_host.log; do get $f $f; done
for t in t_config t_evfail t_stop t_stop2 t_term t_block_r3; do for f in $t/formal_launch/2*/*; do case "$f" in */stderr.log|*/stdout.log) [ $(stat -c %s "$f") -lt 20000 ] || continue;; esac; [ -f "$f" ] && get $t/$(basename $f) $f; done; done
for f in t_evfail/formal_launch/2*/again_*/*; do get t_evfail/again/$(basename $f) $f; done
for f in $R/formal_launch/2*/*; do get ev/$(basename $f) $f; done
get RELEASE.json $R/formal_release/RELEASE.json; get ACCESS_LOG_WOMD_MULTI.jsonl $R/formal/ACCESS_LOG_WOMD_MULTI.jsonl
for f in $R/formal/root/run/*; do [ -f $f ] && get run/$(basename $f) $f; done
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4 && sha256sum wmo_*.py wmo_sandbox.sh cl1005_core.py env.sh deploy.tar ../cfg_v4/config_real.json > $D/V4_SHA256.txt; get V4_SHA256.txt $D/V4_SHA256.txt
ps -u thsxw -o pid,lstart,args | grep "cl1135/s05" | grep -v grep | grep -v "tmux: server" | cut -c1-200 > $D/STILL_RUNNING.txt; get STILL_RUNNING.txt $D/STILL_RUNNING.txt
echo "== digests of what was placed"; cd $D && sha256sum call_formal.sh wmo_start_common.sh wmo_evidence.py make_release.py fill_ruling_sha.py verify_release.py
echo "== work folder"; ls /home/thsxw/cl131/cl1005_multiobj/womd
