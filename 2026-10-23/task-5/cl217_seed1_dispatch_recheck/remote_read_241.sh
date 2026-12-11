nvidia-smi
# CL217 read-only check on 241: no writes, no process control, no truth/confirmation/sealed paths.
echo "=== date"; date -Iseconds; hostname; id -un
echo "=== gpu"
nvidia-smi --query-gpu=index,pci.bus_id,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader
echo "=== gpu_apps"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,stat=,args= -p "$p" | cut -c1-200; done
echo "=== host"; nproc; free -b | head -2; uptime
echo "=== df"; df -B1 /home /mnt/evo
H() { if [ -f "$1" ]; then ionice -c3 nice -n 19 sha256sum "$1"; else echo "MISSING  $1"; fi; }
S() { if [ -e "$1" ]; then stat -c 'STAT %s %y %F %n' "$1"; else echo "MISSING  $1"; fi; }
DEV=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
R=/home/thsxw/cl131; C7=$R/formal_s20261007; C8=$R/formal_s20261008
echo "=== stat"
S $DEV/h5_b1/0.h5; S $PY; S $UR; S $DEV/data/h5/dev-v1-autobot-full/0.h5
echo "=== sha"
for f in \
 $DEV/h5_b1/provenance.jsonl $DEV/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json \
 $C7/cache_v2/HEADER.json $C7/cache_v2/WINDOWS.jsonl $C7/ledger/HEADER.json \
 $C8/ledger/HEADER.json $C8/code/bound_seed2.json $C8/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md \
 $R/cl149_gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md \
 $C8/cl167/inputs/development_v2_full_recordings.csv $C8/cl167/inputs/a3_783.csv $C8/cl167/stat_inference.py \
 $C8/cl167/cl100_f3_scorer/ego_scorer.py $C8/cl167/cl100_f3_scorer/reference_predictors.py \
 $C8/cl167/cl152_desc.py $C8/cl167/cl167_wrap.py \
 $C8/cl167/scoring/out/actions.csv $C8/cl167/scoring/out/windows.csv $C8/cl167/scoring/out/SUMMARY.json \
 $C8/cl167/desc/out/window_quantities.csv $C8/cl167/desc/out/T1_B1.csv $C8/cl167/desc/out/BANDS.json \
 $C8/cl167/desc/out/T2_B2.csv $C8/cl167/desc/out/T3_B4.csv \
 $R/cl151_scoring/out/windows.csv $R/cl151_scoring/out/actions.csv $R/cl151_scoring/out/SUMMARY.json \
 $R/cl151_scoring/cl100_f3_scorer/ego_scorer.py $R/cl151_scoring/cl100_f3_scorer/reference_predictors.py \
 $R/cl152_desc/out/window_quantities.csv $R/cl152_desc/out/T1_B1.csv $R/cl152_desc/out/BANDS.json \
 $R/cl152_desc/out/T2_B2.csv $R/cl152_desc/out/T3_B4.csv \
 $R/cl155_posthoc/cl155_posthoc.py $R/cl155_posthoc/out/T4_A4_cross_metric.csv $R/cl158_posthoc2/cl158_posthoc2.py \
 $R/cl169_posthoc_s3/store/store_s2.npz $R/cl169_posthoc_s3/store/store_s3.npz \
 $R/cl169_posthoc_s3/store/store_s2.sha256 $R/cl169_posthoc_s3/store/store_s3.sha256 \
 $R/cl169_posthoc_s3/cl169_store.py $R/cl169_posthoc_s3/cl169_wrap155.py $R/cl169_posthoc_s3/cl169_wrap158.py \
 $R/cl172_additivity/sampler/cl172_sampler.py $R/cl172_additivity/run/cl172_run.py $R/cl172_additivity/run/cl172_analysis.py \
 $R/cl172_additivity/run/s2_r1/PER_WINDOW_B7_s2.csv $R/cl172_additivity/run/s3_r1/PER_WINDOW_B7_s3.csv \
 $R/cl168_cross_seed/cl168_cross.py $R/cl168_cross_seed/cl152_desc.py $R/cl168_cross_seed/stat_inference.py \
 $R/cl168_cross_seed/inputs/development_v2_full_recordings.csv $R/cl168_cross_seed/cl100_f3_scorer/ego_scorer.py \
 $R/cl168_cross_seed/out/T3_oracle_transfer.csv $R/cl168_cross_seed/out/T4_supplement_posthoc.csv \
 $R/cl178_b6/cl178_b6.py $R/cl178_b6/s2/run1/records.csv $R/cl178_b6/s3/run1/records.csv \
 $R/cl178_b6/s2/run1/SUMMARY.json $R/cl178_b6/s3/run1/SUMMARY.json \
 $R/cl189_wrappers/wrap_cl168.py $R/cl189_wrappers/wrap_cl176.py $R/cl189_wrappers/cl189_compare.py $R/cl189_wrappers/cl189_real_tests.py \
 $R/cl173_converter/code/cl173/convert.py $R/cl173_converter/code/cl173/assemble.py $R/cl173_converter/code/cl173/common.py \
 $R/cl173_converter/slices/s20261007_slice/HEADER.json $R/cl173_converter/slices/s20261008_slice/HEADER.json \
 $R/policy_pipeline_v1_0/features/MANIFEST.json \
 ; do H "$f"; done
echo "=== sha_dir cl176 r1"; if [ -d $R/cl176_cross_seed/run/r1 ]; then (cd $R/cl176_cross_seed/run/r1 && ionice -c3 nice -n 19 sha256sum *); else echo "MISSING  $R/cl176_cross_seed/run/r1"; fi
echo "=== sha_dir seed2 code"; if [ -d $C7/code ]; then (cd $C7/code && find . -type f -not -path '*/__pycache__/*' | LC_ALL=C sort | xargs -d '\n' sha256sum); else echo "MISSING  $C7/code"; fi
echo "=== bound_seed2 files under UR"
$PY -I -B -c "
import hashlib, json, os, sys
b = json.load(open(sys.argv[1]))
for rel, want in sorted(b.items()):
    p = os.path.join(sys.argv[2], rel)
    got = hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.isfile(p) else 'MISSING'
    print(rel, want, got, 'OK' if got == want else 'DIFF')
" $C8/code/bound_seed2.json $UR < /dev/null
echo "=== seed1 target dir (CL181 creates it new)"; ls -ld $R/formal_s20261006 2>&1
echo "=== CL207 deleted base dir"; ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/ 2>&1
echo "=== du"
for d in $C8/ledger $C8/cl167 $C8/gate $C8/code $C8/ckpt $C8/t3 $C8/out $C7/ledger $C7/cache_v2 $C7/code \
 $R/cl169_posthoc_s3 $R/cl172_additivity $R/cl168_cross_seed $R/cl176_cross_seed $R/cl178_b6 $R/cl189_wrappers $R/cl173_converter; do
  if [ -e "$d" ]; then ionice -c3 nice -n 19 du -sb "$d"; else echo "MISSING  $d"; fi
done
echo "=== H5 sha (last, slow)"; H $DEV/h5_b1/0.h5
date -Iseconds
echo "=== end"
