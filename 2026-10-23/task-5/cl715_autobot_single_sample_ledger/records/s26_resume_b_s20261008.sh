# CL715 s26: relaunch seed 20261008's batch-1 ledger after the chain's full run stopped on its time limit, then its B comparison.
# Approved by the user in chat 2026-11-28 ("Yes, relaunch") together with the ruling that sharing GPU0 with another user's process is
# allowed (so the chain's "GPU0 has no compute process" check is not repeated here). Same tool, cache, checkpoint, settings and
# output dir as the chain (run_b.sh): the tool skips every shard whose SHA verifies and builds the rest. GPU0 only (bus 02:00.0).
# Writes only in this task's dir: b/run_b_resume_s20261008.sh, b/resume_s20261008.rc, b/s20261008/out/full_resume.*,
# b/s20261008/compare/.
# Time limit (basis): remaining actions / the rate measured over the last 3600 s of shards written (from the shard file times and
# the n_actions of their LEDGER rows), times 1.5, at least 3600 s. Comparison 3600 s (seed 20261006 took 4:56).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
S=$D/b/s20261008
R=$D/b/resume_s20261008.rc
grep -q '^seed 20261008 full rc=' $D/b/chain.rc && grep -q '^DONE' $D/b/chain.rc || { echo "STOP: the chain has not stopped"; exit 3; }
grep -q '^seed 20261008 full rc=0' $D/b/chain.rc && { echo "STOP: the full run ended rc=0; no relaunch needed"; exit 3; }
for p in $R $D/b/run_b_resume_s20261008.sh $S/out/full_resume.log $S/compare; do test -e $p && { echo "STOP: $p exists"; exit 3; }; done
LIVE=$(ps -u thsxw -o pid=,args= | awk '$2 ~ /python$/ && / -m cl131[.]ledger / && /s20261008[/]ledger/ {print $1}')
[ -z "$LIVE" ] || { echo "STOP: a ledger process for s20261008 is still running: $LIVE"; exit 3; }
tail -3 $D/b/chain.rc
df -B1 /home | tail -1
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
ALL=$(grep -o '"all_actions":[0-9]*' $D/out/counts.json | cut -d: -f2)
DONEA=$(grep -o '"n_actions":[0-9]*' $S/ledger/LEDGER.jsonl | cut -d: -f2 | awk '{s+=$1} END{print s+0}')
NOW=$(date +%s)
RECENT=$(grep -o '"file":"[^"]*","n_actions":[0-9]*' $S/ledger/LEDGER.jsonl | sed 's/"file":"\([^"]*\)","n_actions":\([0-9]*\)/\1 \2/' | \
  while read f n; do m=$(stat -c %Y $S/ledger/$f 2>/dev/null || echo 0); [ $m -ge $((NOW-3600)) ] && echo $n; done | awk '{s+=$1} END{print s+0}')
REM=$((ALL-DONEA))
echo "all_actions=$ALL built_actions=$DONEA remaining=$REM actions_in_last_3600s=$RECENT rows=$(wc -l < $S/ledger/LEDGER.jsonl)"
[ "$RECENT" -gt 0 ] || { echo "STOP: no shard written in the last hour; no rate to extrapolate"; exit 3; }
LIM=$(awk -v r=$REM -v a=$RECENT 'BEGIN{x=r/(a/3600.0); l=int(1.5*x); if (l<3600) l=3600; printf "%d", l}')
EX=$(awk -v r=$REM -v a=$RECENT 'BEGIN{printf "%d", r/(a/3600.0)}')
echo "extrapolated_remaining_s=$EX limit_s=$LIM"
cat > $D/b/run_b_resume_s20261008.sh <<RUN
D=$D
B=$B
S=$S
R=$R
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
export CUDA_VISIBLE_DEVICES=0 CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONPATH=\$B/formal_s20261007/code MPLCONFIGDIR=\$D/work/mpl
cd \$D/code
echo "seed 20261008 resume start \$(date -Iseconds) remaining_actions=$REM extrapolated_s=$EX limit_s=$LIM" >> \$R
timeout $LIM /usr/bin/time -v -o \$S/out/full_resume.time \$PY -B -m cl131.ledger --cache \$B/formal_s20261007/cache_v2 --out \$S/ledger \\
  --unitraj-root \$UR --bound-json \$B/formal_s20261007/code/bound_seed2.json \\
  --checkpoint \$B/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt \\
  --checkpoint-sha256 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 \\
  --device cuda:0 --matmul-precision highest --batch-size 1 --store xy30 < /dev/null > \$S/out/full_resume.log 2>&1
rc=\$?; echo "seed 20261008 resume rc=\$rc end \$(date -Iseconds)" >> \$R
if [ \$rc -eq 0 ]; then
  echo "seed 20261008 compare start \$(date -Iseconds)" >> \$R
  timeout 3600 /usr/bin/time -v -o \$S/out/compare.time \$PY -B cl715_b_compare.py --formal \$B/formal_s20261008/ledger --new \$S/ledger \\
    --out-dir \$S/compare < /dev/null > \$S/out/compare.log 2>&1
  rc=\$?; echo "seed 20261008 compare rc=\$rc end \$(date -Iseconds)" >> \$R
fi
echo "DONE \$(date -Iseconds)" >> \$R
RUN
sha256sum $D/b/run_b_resume_s20261008.sh
cat $D/b/run_b_resume_s20261008.sh
nohup setsid sh $D/b/run_b_resume_s20261008.sh < /dev/null > $D/b/resume_s20261008_wrapper.log 2>&1 &
echo "launched pid $!"
sleep 45
cat $R
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=gpu_bus_id,pid --format=csv,noheader | awk -F', ' '$1=="00000000:02:00.0"{print $2}'); do
  ps -o pid=,user=,etime=,args= -p $p | cut -c1-240
done
date -Iseconds
echo "=== end"
