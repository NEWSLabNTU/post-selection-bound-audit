set -u
# CL992-S3 phase B, before deploy 2 (owner 2026-12-07 22:47: first re-check the digests of the deployed code). Read-only:
# writes nothing, signals nothing.  sha256sum -c of the 20 deploy-1 files under womd_v1/code against the digests in
# records/DEPLOY1_142_RECORD.txt lines 3-22 (fed through builtin printf, no here-document); the names deploy 2 will add
# must be absent; the step 6-8 output folders must be absent; gate scan; df, free, load; GPU list (-L only); MTR pid dir.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1; PY=/home/thsxw/cl464/venv310/bin/python
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
cd $W/code || exit 2
echo "== deploy-1 digests (20 files)"
printf '%s\n' \
'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f  E/corrected_target_gate.py' \
'4ba83f7c4e6b146341bf859b9abd091f9f2117121d51959b45336f95c3832f59  E/external_approval_contract.py' \
'1181c0ed416a12be5e8247a323c5a5b2120e5f341fa69e30371b2bba32741aa7  E/frozen_sample_expectations.py' \
'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805  E/ledger_client.py' \
'c70d0df0879d7b7d90347f4d670fb773a33d8f13e884fe31b1f772f0233a0031  E/native_h5_ledger_adapter.py' \
'7c6935403f60cc34eec04b7536b8b7b90cb5a7f7b0ff918a6945e56d29c12cfe  E/reservation_semantics_v1.py' \
'74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c  E/run_dynamic_autobot_sample.py' \
'1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4  TRAIN_SHARDS_v1.txt' \
'3ae622f682e6a365f279c3cc20b3316a1875b9b118554cb5ed1067f93222ed92  known_exceptions.py' \
'e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f  run_full_autobot_h5.py' \
'07ae2f6f4a784e01842b5f9f348612491d31e6a6996a3e7ea20d544d3a90494a  s3_config_wf.py' \
'fa09b4075cf940d81b38d89153665a3a63096161f1d589a204b9346d84d01dc9  s3_guard.py' \
'7afe3883dc88fd2bfa40b91df7557300b79a9b96abcd6cdb5b6c10f729affa3b  s3_paths_wf.py' \
'dfd9bbe8fa52432c1a246c10abf9f8448c7d8dcb8bc117cdefe966bad54ed444  s3_run_child.py' \
'052ca3e010d58a6402524af7f804f8718ca7e6052107ffab7848cca7b791769a  s3_run_shard.sh' \
'9f7f515c09e1a691f1b076a715cab6e0f3db8e63edfed284363ddda1bfd3b720  s3_throttle_r3.py' \
'f6d80ea3ed08ef96eb976c650b2d5eb46c82b852af0d2e022cf92134f75d4e84  s3_write_wf.py' \
'2bd635a083bc5faca57c69267489db8279e9c0f56c9f8e63b5ad234fd48bc29f  s3checks_r2.py' \
'cb660212e6e3434d929a10f609ed4fc4ccce131204fee399ff953c14e40211db  wf_native.py' \
'20365c36a7abd6a4e78a51565c8fb76c85ea83f64059e09f57fdfebd6d8242ff  writer_bindings_142.json' \
| sha256sum -c -; echo "SHA_RC $?"
echo "== code listing (names, sizes, modes)"; ls -l $W/code | sed 1d; ls -l $W/code/E | sed 1d
echo "== deploy-2 names must be absent"
for n in s3_throttle_r4a.py s3_controller_wf_r4a.py s3_repack_all_r4a.sh s3checks_r4a.py s3checks_r3.py s3_read_all_wf_r2.py s3_read_all_r2.sh s3_relist.py repack_h5.py verify_repack.py baselines.json controller_142.json lines_142.json; do [ -e "$W/code/$n" ] && echo "PRESENT $n" || echo "absent $n"; done
echo "== step 6-8 outputs must be absent"
for d in cache_raw cache_lzf logs/full logs/full_controller logs/lzf logs/gate_scans.jsonl p8 receipts/step6 receipts/step7 receipts/step8 logs/jobs/step678_r1 logs/jobs/trial_step678_r1; do [ -e "$W/$d" ] && echo "PRESENT $d" || echo "absent $d"; done
echo "== top level of womd_v1"; ls $W; echo "== logs"; ls $W/logs; echo "== receipts"; ls $W/receipts
echo "== gate"; nice -n 19 $PY -I -B $W/code/s3_throttle_r3.py gate; echo "GATE_RC $?"
echo "== df/free/load"; df -B1 /tmp3 | tail -n 1; grep MemAvailable /proc/meminfo; cat /proc/loadavg
echo "== GPUs"; nvidia-smi -L
echo "== MTR pid dir"; [ -d /proc/632320 ] && echo "PID632320 present" || echo "PID632320 absent"
echo "CLOCK_END $(date '+%F %T %z')"
