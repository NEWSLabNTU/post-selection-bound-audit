D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02; R=$D/reh
date -Iseconds
get() { echo "FILE $1 $(sha256sum "$2" | cut -c1-64) $(base64 -w0 "$2")"; }
cd $D
for f in chain.log select.log SELECTED.json pre_*.log pre_*/PREFLIGHT_B.json pre_*/root/run/EVENTS.jsonl q/q2.log q/q3.log q/Q2.json q/q2.rc q/q3.rc t_*/formal_launch/*.txt t_config/formal_launch/2*/* t_env_*/formal_launch/2*/*; do [ -f "$f" ] && get $f $f; done
for f in $R/formal_launch/2*/*; do get ev/$(basename $f) $f; done
for f in $R/formal_launch/*.txt; do get reh_launch/$(basename $f) $f; done
get RELEASE.json $R/formal_release/RELEASE.json; get RELEASE.json.sha256 $R/formal_release/RELEASE.json.sha256
get ACCESS_LOG_WOMD_MULTI.jsonl $R/formal/ACCESS_LOG_WOMD_MULTI.jsonl
for f in $R/formal/root/run/*; do [ -f $f ] && get run/$(basename $f) $f; done
echo "== mine still running"; ps -u thsxw -o pid,lstart,args | grep "cl1005_multiobj" | grep -v grep | cut -c1-160
ls -d /home/thsxw/cl131/cl1005_multiobj/womd/formal* 2>&1
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4 && sha256sum wmo_*.py wmo_sandbox.sh cl1005_core.py env.sh deploy.tar; sha256sum ../cfg_v4/config_real.json
echo "== files"; cd $D && find . -type f -printf '%m %s %P\n' | LC_ALL=C sort -k3
