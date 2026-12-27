# full read-back of each production ledger once its exit code 0 is there; CPU only
P=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/prod_r1
cd $P/chain_r3/tools || exit 2
for i in $(seq 1 5760); do [ -f $P/log/prod_s08_gpu1/prod_formal_s08.rc ] && break; sleep 0; done
if [ "$(cat $P/log/prod_s08_gpu1/prod_formal_s08.rc 2>/dev/null)" = 0 ]; then
  bash /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/stub.sh -B readback_ledger.py /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/lab/ledgers_4090_20261212/prod_formal_s08 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/lab/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s08_gpu1/READBACK_prod_formal_s08.json > $P/log/prod_s08_gpu1/READBACK_prod_formal_s08.out 2>&1
  RC=$?
  echo "$(date -Is) prod_formal_s08 READBACK_EXIT $RC"
else
  echo "$(date -Is) prod_formal_s08 NOT_READ_BACK"
fi
for i in $(seq 1 5760); do [ -f $P/log/prod_s08_gpu1/prod_certificate_s08.rc ] && break; sleep 0; done
if [ "$(cat $P/log/prod_s08_gpu1/prod_certificate_s08.rc 2>/dev/null)" = 0 ]; then
  bash /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/stub.sh -B readback_ledger.py /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/lab/ledgers_4090_20261212/prod_certificate_s08 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts1/readback_fails/lab/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s08_gpu1/READBACK_prod_certificate_s08.json > $P/log/prod_s08_gpu1/READBACK_prod_certificate_s08.out 2>&1
  RC=$?
  echo "$(date -Is) prod_certificate_s08 READBACK_EXIT $RC"
else
  echo "$(date -Is) prod_certificate_s08 NOT_READ_BACK"
fi
