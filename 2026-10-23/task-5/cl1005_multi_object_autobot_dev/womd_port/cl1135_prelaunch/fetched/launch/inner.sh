# written by the launcher
declare -- MODE="standin"
declare -- CONFIG="/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/config_reh.json"
declare -- CONFIG_SHA="94e5485f3d82b23eced2ad370f8f8f9d256893983089b6ecafded0b13aa465bb"
declare -- HOLD="/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal"
declare -- ACCESS_LOG="/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal/ACCESS_LOG_WOMD_MULTI.jsonl"
declare -- EV="/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal_launch"
declare -- ROOT="/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal/root"
declare -- V="/home/thsxw/cl131/cl1005_multiobj/womd/v4"
declare -- SMI="/usr/bin/nvidia-smi"
declare -- SAMPLE_SECONDS="30"
declare -- REL="/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/reh/formal_release/RELEASE.json"
declare -- REL_SHA="fd07fd92d4513b88cf6ace3ad8f51de9d34868d0a6f5d46b2c0a31851cc26cb2"
declare -- LINE_SHA="76434451a25749d2b6062d2a168f09adfac179902bb654ebaff1dc99ea91accf"
card () 
{ 
    echo "$(date -Iseconds) gpu0 free_mib=$($SMI --query-gpu=memory.free --format=csv,noheader,nounits -i 0) used_mib=$($SMI --query-gpu=memory.used --format=csv,noheader,nounits -i 0)";
    $SMI --query-compute-apps=pid,used_memory --format=csv,noheader,nounits -i 0 | while IFS=', ' read -r p m; do
        echo "  pid=$p user=$(ps -o user:20= -p "$p" 2>/dev/null | tr -d ' ') used_mib=$m";
    done
}
room () 
{ 
    df -B1 --output=target,avail /mnt/evo /home | tail -2;
    grep MemAvailable /proc/meminfo
}
set -u
umask 077
trap '' HUP                                  # a lost terminal must not end the one run
. $V/env.sh
cd $V || exit 9
ionice -c2 -n7 nice -n 19 python -B wmo_label.py --mode $MODE \
  --config $CONFIG \
  --config-sha $CONFIG_SHA \
  --root $ROOT \
  --release $REL --release-sha $REL_SHA --shared-line $LINE_SHA > $EV/stdout.log 2> >(tee $EV/stderr.log >&2) &
PID=$!
echo $PID > $EV/PID
( while [ ! -e $EV/EXIT ]; do card; sleep $SAMPLE_SECONDS; done ) 2>/dev/null | tee $EV/DURING.txt &
wait $PID
RC=$?
echo $RC > $EV/EXIT
sha() { if [ -f "$1" ]; then echo "\"$(sha256sum "$1" | cut -c1-64)\""; else echo null; fi; }
{ echo "label process ended $(date -Iseconds) rc=$RC"; room; card; } > $EV/AFTER.txt
if [ -d $HOLD ]; then (cd $HOLD && LC_ALL=C find . -printf '%y %m %s %TY-%Tm-%TdT%TH:%TM %P\n' | LC_ALL=C sort -k5) > $EV/FILES.txt; else echo "run folder absent" > $EV/FILES.txt; fi
F=null; for n in DONE STOP; do [ -f $ROOT/run/$n.json ] && F="\"$n.json\""; done
A=$(ls $ROOT/run/ACCESS_*.jsonl 2>/dev/null | head -1)
echo "{\"exit_code\": $RC, \"final_record\": $F, \"final_record_sha256\": $(sha $ROOT/run/$(echo $F | tr -d '"')), \"results_main_sha256\": $(sha $ROOT/RESULTS_MAIN.json), \"results_descriptive_sha256\": $(sha $ROOT/RESULTS_DESCRIPTIVE.json), \"server_log_sha256\": $(sha $ACCESS_LOG), \"access_record_sha256\": $(sha "$A")}" > $EV/END_FACTS.json
echo "$(date -Iseconds) evidence complete" | tee $EV/COMPLETE
