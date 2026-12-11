nvidia-smi -L
# CL992-S3 phase B step 8, P10 (142): the 100 lzf roots through the formal entry's functions (s3_read_all_wf.py), then
# s3checks_r2.py p10 on its receipt.  Runs only after the reviewer's ruling on REPORT_CL992_S3_PHASE_B_PREP_01 section 2.
# r2 (copy of s3_read_all.sh e9f2e380...; review 8ec47730 section 4): s3_read_all_wf_r2.py and s3checks_r3.py p10 with the
# bound config, so P10 fails on a root digest that differs from DONE_LZF.json, a reader status not PASS, or a wrong seed.
# r3 (copy of s3_read_all_r2.sh 07039a0c...; executor repair 2026-12-08, own tool defect): r2 wrote "--config/tmp3/..."
# with no space, which argparse refuses, so its check line could never run.  The only change is that space and this
# comment; the reader line, the check's arguments and the config digest are r2's.
set -eu
W=/tmp3/thsxw_wf/womd_v1; C=$W/code; PY=/home/thsxw/cl464/venv310/bin/python
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet
test ! -e $W/logs/p10 || { echo "STOP: logs/p10 exists"; exit 6; }
mkdir -p $W/logs/p10_child
cd $C
nice -n 19 ionice -c2 -n7 $PY -B s3_run_child.py $W/logs/p10_child/child_reader.json -- $PY -B s3_read_all_wf_r2.py
nice -n 19 ionice -c2 -n7 $PY -B s3checks_r3.py p10 --roots $W/logs/p10/lzf_roots.txt --shard-list $C/TRAIN_SHARDS_v1.txt \
  --receipt $W/logs/p10/p10_receipt.json --written-counts $W/logs/p10/written_counts.json --raw-prefix $W/cache_raw/ \
  --config /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json --config-sha c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b > $W/logs/p10_child/P10_check.txt 2>&1
tail -3 $W/logs/p10_child/P10_check.txt
