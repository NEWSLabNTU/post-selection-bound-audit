nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
[ "$(hostname)" = newslab-118-server ]
cd $P
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
echo '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79  tools/ledger_4090_s07_pc.py' | sha256sum -c --quiet
df -BG --output=avail /home/thsxw/labdrive_home $P | tail -2
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s07
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s07
test ! -e ctl/prod_formal_s07
test ! -e ctl/prod_certificate_s07
echo '537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790  chain_r3/tools/readback_ledger.py' | sha256sum -c --quiet
mkdir -p release
mkdir log/prod_s07_gpu1 jobs/prod_s07_gpu1
test ! -e $P/jobs/prod_s07_gpu1/ORDER.txt
cat > $P/jobs/prod_s07_gpu1/ORDER.txt <<'EOF_0'
prod_formal_s07 50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363 4926b2520e514996363bc85bb35403cdb9b6b5e2b5e6635cfb2a7b42e82b4237 13568
prod_certificate_s07 954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2 eb2de3efc3e6a0bf2cfc680e741bc9a8d504f2d1672a711f969203b4b73982e0 8192
EOF_0
echo 'df1e881dc897a353081cb232eb7bf1f52e42e02b9a262fe0997982cd4cd0b81c  jobs/prod_s07_gpu1/ORDER.txt' | sha256sum -c --quiet
test ! -e $P/jobs/prod_s07_gpu1/prod_certificate_s07.json
cat > $P/jobs/prod_s07_gpu1/prod_certificate_s07.json <<'EOF_1'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/prod_certificate_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "prod_certificate_s07",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s07",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/prod_certificate_s07.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261007,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/prod_certificate_s07",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 8
}
EOF_1
echo '954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2  jobs/prod_s07_gpu1/prod_certificate_s07.json' | sha256sum -c --quiet
test ! -e $P/jobs/prod_s07_gpu1/prod_formal_s07.json
cat > $P/jobs/prod_s07_gpu1/prod_formal_s07.json <<'EOF_2'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/prod_formal_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "prod_formal_s07",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s07",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/prod_formal_s07.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261007,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/prod_formal_s07",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_2
echo '50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363  jobs/prod_s07_gpu1/prod_formal_s07.json' | sha256sum -c --quiet
test ! -e $P/release/prod_certificate_s07.json
cat > $P/release/prod_certificate_s07.json <<'EOF_3'
{
 "job_core_sha256": "eb2de3efc3e6a0bf2cfc680e741bc9a8d504f2d1672a711f969203b4b73982e0",
 "release_doc_sha256": "ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261007
}
EOF_3
echo '97a5eb06f43ccb893cba79427ba0632b8e94853d44b7f9468b7e70507774d7d0  release/prod_certificate_s07.json' | sha256sum -c --quiet
test ! -e $P/release/prod_formal_s07.json
cat > $P/release/prod_formal_s07.json <<'EOF_4'
{
 "job_core_sha256": "4926b2520e514996363bc85bb35403cdb9b6b5e2b5e6635cfb2a7b42e82b4237",
 "release_doc_sha256": "ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261007
}
EOF_4
echo '16f4c1302c1de5bc1df0292e2dae2d5f59c7bfc1dd443e3c15ec9769c1b939db  release/prod_formal_s07.json' | sha256sum -c --quiet
test ! -e $P/tools/chain_prod_s07.sh
cat > $P/tools/chain_prod_s07.sh <<'EOF_5'
# usage: bash chain_prod.sh SET CARD_UUID     Runs the production jobs of jobs/SET/ORDER.txt one after another on one card of 118.
# A job that ends with a failed worker (3) is continued with the same command, at most twice: the program keeps every shard whose digest is right.
# A busy card (4) is waited for, 120 s at a time, at most a day; nothing is started beside another process.  Any other end stops the chain.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
PAUSE=60
SET=$1
CARD=$2
L=$P/log/$SET
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P" || exit 2
while read -r JOB SHA CORE MIB; do
  WAITS=0
  FAILS=0
  while :; do
    echo "$(date -Is) start $JOB waits $WAITS failures $FAILS"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_s07_pc.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); sleep $PAUSE; continue; fi
    if [ $RC -eq 3 ] && [ $FAILS -lt 2 ]; then FAILS=$((FAILS+1)); sleep 10; continue; fi
    break
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -ne 0 ]; then echo "$(date -Is) CHAIN_STOPPED at $JOB"; exit 1; fi
done < "$P/jobs/$SET/ORDER.txt"
echo "$(date -Is) CHAIN_COMPLETE"
EOF_5
echo '3c284908edc9b7fc198e0ea5becf5f137bb7124674faad24e0965f4401b380b6  tools/chain_prod_s07.sh' | sha256sum -c --quiet
test ! -e $P/tools/readback_s07.sh
cat > $P/tools/readback_s07.sh <<'EOF_6'
# full read-back of each production ledger once its exit code 0 is there; CPU only
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/chain_r3/tools || exit 2
for i in $(seq 1 5760); do [ -f $P/log/prod_s07_gpu1/prod_formal_s07.rc ] && break; sleep 60; done
if [ "$(cat $P/log/prod_s07_gpu1/prod_formal_s07.rc 2>/dev/null)" = 0 ]; then
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B readback_ledger.py /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s07 50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363 /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s07_gpu1/READBACK_prod_formal_s07.json > $P/log/prod_s07_gpu1/READBACK_prod_formal_s07.out 2>&1
  echo "$(date -Is) prod_formal_s07 READBACK_EXIT $?"
else
  echo "$(date -Is) prod_formal_s07 NOT_READ_BACK"
fi
for i in $(seq 1 5760); do [ -f $P/log/prod_s07_gpu1/prod_certificate_s07.rc ] && break; sleep 60; done
if [ "$(cat $P/log/prod_s07_gpu1/prod_certificate_s07.rc 2>/dev/null)" = 0 ]; then
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B readback_ledger.py /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s07 954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2 /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s07_gpu1/READBACK_prod_certificate_s07.json > $P/log/prod_s07_gpu1/READBACK_prod_certificate_s07.out 2>&1
  echo "$(date -Is) prod_certificate_s07 READBACK_EXIT $?"
else
  echo "$(date -Is) prod_certificate_s07 NOT_READ_BACK"
fi
EOF_6
echo '9cc23c6380d2f34f9eceb3445c9ce928076bf4ace6f62464fb5b304f1f1afc30  tools/readback_s07.sh' | sha256sum -c --quiet
echo FILES_OK 7
setsid nohup bash tools/chain_prod_s07.sh prod_s07_gpu1 $CARD > log/prod_s07_gpu1/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
setsid nohup bash tools/readback_s07.sh > log/prod_s07_gpu1/readback.log 2>&1 < /dev/null &
echo "READBACK_PID $!"
sleep 100
cat log/prod_s07_gpu1/chain.log
tail -n 4 log/prod_s07_gpu1/*.out | cut -c1-500
tail -c 600 log/prod_s07_gpu1/*.err
nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
echo START_DONE
