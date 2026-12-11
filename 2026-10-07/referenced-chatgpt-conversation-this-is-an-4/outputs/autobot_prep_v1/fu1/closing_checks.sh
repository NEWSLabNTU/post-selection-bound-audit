#!/bin/bash
# follow-up 1: closing checks (read-only except for the files written under fu1/ and snapshots/*fu1_post*)
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
P=/root/autodl-tmp/autobot_prep_v1; F=$P/fu1; cd $P
mkdir -p $F/diffs
diff -u impl/train_wrapper.py impl_v2/train_wrapper.py > $F/diffs/train_wrapper.v1_to_v2.diff
diff -u impl/simple_models.py impl_v2/simple_models.py > $F/diffs/simple_models.v1_to_v2.diff
diff -u tests/test_all.py tests_v2/test_all.py > $F/diffs/test_all.v1_to_v2.diff
diff -u tests/test_checkpoint_roundtrip.py tests_v2/test_checkpoint_roundtrip.py > $F/diffs/test_checkpoint_roundtrip.v1_to_v2.diff
diff -u smoke/compare_runs.py smoke_v2/compare_runs.py > $F/diffs/compare_runs.v1_to_v2.diff
diff -u smoke/run_smoke.sh smoke_v2/run_smoke.sh > $F/diffs/run_smoke.v1_to_v2.diff
wc -l $F/diffs/*.diff
echo "--- snapshot post"
bash $F/snapshot_fu1.sh post
O=$P/snapshots
cmp $O/host48329_env_fu1_pre.tsv $O/host48329_env_fu1_post.tsv && echo ENV_LISTING_IDENTICAL
cmp $O/host48329_fu1_pre.tsv $O/host48329_fu1_post.tsv && echo HOST_LISTING_IDENTICAL || { echo HOST_LISTING_DIFF; diff $O/host48329_fu1_pre.tsv $O/host48329_fu1_post.tsv | head -20; }
cmp $O/prep_own_sha256_fu1_pre.txt $O/prep_own_sha256_fu1_post.txt && echo PREP_OWN_FILES_SHA_IDENTICAL || { echo PREP_OWN_DIFF; diff $O/prep_own_sha256_fu1_pre.txt $O/prep_own_sha256_fu1_post.txt | head; }
cmp $O/prep_own_listing_fu1_pre.tsv $O/prep_own_listing_fu1_post.tsv && echo PREP_OWN_RUNS_ITEM4_LISTING_IDENTICAL || { echo PREP_OWN_LISTING_DIFF; diff $O/prep_own_listing_fu1_pre.tsv $O/prep_own_listing_fu1_post.tsv | head; }
echo "--- repos (git --no-optional-locks)"
for r in UniTraj scenarionet nuplan-devkit; do d=/root/autodl-tmp/autobot_cert_v1/repos/$r; echo "$r HEAD $(git -C $d --no-optional-locks rev-parse HEAD) changes: $(git -C $d --no-optional-locks status --porcelain | wc -l)"; done
echo "--- stray files"
find $P/impl_v2 $P/tests_v2 $P/smoke_v2 $P/fu1 /root/autodl-tmp/autobot_cert_v1/repos -name __pycache__ 2>/dev/null | head -5; echo "pycache dirs listed above: $(find $P/impl_v2 $P/tests_v2 $P/smoke_v2 $P/fu1 /root/autodl-tmp/autobot_cert_v1/repos -name __pycache__ 2>/dev/null | wc -l)"
find $P/fu1 $P/smoke_v2 -maxdepth 3 \( -name lightning_logs -o -name wandb -o -name unitraj_ckpt \) | head
ls $P/tests_v2 | tr '\n' ' '; echo
echo "--- processes recorded in this follow-up"
n=0; alive=0
for pid in $(awk -F, '$4 ~ /^(fu1|smoke_v2)/ {print $1}' $P/logs/pids.csv); do n=$((n+1)); kill -0 $pid 2>/dev/null && { alive=$((alive+1)); echo "ALIVE $pid"; }; done
echo "recorded $n alive $alive"; grep -c . $P/logs/pids.csv
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | wc -l
(date -u +%FT%TZ; nvidia-smi; nvidia-smi --query-compute-apps=pid,used_memory --format=csv; ps -eo pid,ni,pcpu,etime,args --sort=-pcpu | head -12) > $F/running_after_fu1.txt 2>&1
echo "--- smoke A (AutoBot) first 12 epochs against the native 12-epoch run"
/root/miniconda3/envs/autobot_v1/bin/python -B - <<EOF
import json
jl = lambda p: [json.loads(l) for l in open(p) if l.strip()]
n = jl('$F/cmp12/native/steps.jsonl'); a = jl('$P/smoke_v2/runs/autobot_A/steps.jsonl'); ne = jl('$F/cmp12/native/epochs.jsonl'); ae = jl('$P/smoke_v2/runs/autobot_A/epochs.jsonl')
r = dict(steps_compared=len(n), loss_bitwise=all(x['loss_hex'] == y['loss_hex'] for x, y in zip(n, a)), epoch_end_parameters_and_optimizer_state_hash_equal=all((x['model_sha256'], x['optimizer_state_sha256']) == (y['model_sha256'], y['optimizer_state_sha256']) for x, y in zip(ne, ae)), epochs_compared=len(ne))
json.dump(r, open('$F/smokeA_first12_vs_native.json', 'w'), indent=1); print(r)
EOF
df -h /root/autodl-tmp | tail -1; du -sh $P $P/fu1 $P/smoke_v2 $P/impl_v2 $P/tests_v2 | tr '\n' ' '; echo
echo "$(date -u +%FT%TZ) fu1: closing checks done" >> $P/logs/commands.log
