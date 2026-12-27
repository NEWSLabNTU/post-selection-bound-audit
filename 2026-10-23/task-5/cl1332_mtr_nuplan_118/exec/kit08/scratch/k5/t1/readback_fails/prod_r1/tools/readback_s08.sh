# full read-back of each production ledger once its exit code 0 is there; CPU only
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/chain_r3/tools || exit 2
for i in $(seq 1 5760); do [ -f $P/log/prod_s08_gpu1/prod_formal_s08.rc ] && break; sleep 60; done
if [ "$(cat $P/log/prod_s08_gpu1/prod_formal_s08.rc 2>/dev/null)" = 0 ]; then
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B readback_ledger.py /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s08 b0561e81d54eb59ef71c618f69fea46dda0b3f127fe0fda15d6356c068d3d896 /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s08_gpu1/READBACK_prod_formal_s08.json > $P/log/prod_s08_gpu1/READBACK_prod_formal_s08.out 2>&1
  RC=$?
  echo "$(date -Is) prod_formal_s08 READBACK_EXIT $RC"
else
  echo "$(date -Is) prod_formal_s08 NOT_READ_BACK"
fi
for i in $(seq 1 5760); do [ -f $P/log/prod_s08_gpu1/prod_certificate_s08.rc ] && break; sleep 60; done
if [ "$(cat $P/log/prod_s08_gpu1/prod_certificate_s08.rc 2>/dev/null)" = 0 ]; then
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B readback_ledger.py /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s08 61c8b357b308b56589796a3590220d01e462b671962e9a3d821ba3f66f40f234 /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s08_gpu1/READBACK_prod_certificate_s08.json > $P/log/prod_s08_gpu1/READBACK_prod_certificate_s08.out 2>&1
  RC=$?
  echo "$(date -Is) prod_certificate_s08 READBACK_EXIT $RC"
else
  echo "$(date -Is) prod_certificate_s08 NOT_READ_BACK"
fi
