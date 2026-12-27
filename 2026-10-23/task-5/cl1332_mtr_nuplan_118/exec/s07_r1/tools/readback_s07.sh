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
