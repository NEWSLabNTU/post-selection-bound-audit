nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1167 section 2, step 1 on 243, read only: what is there.
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; tmux ls 2>&1; df -B1 --output=avail,target /mnt/disk1 /; nproc --all; cut -d' ' -f1-3 /proc/loadavg
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; B=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
for d in $A $B; do echo "== $d"; ls -la $d; find $d -maxdepth 3 -type d ! -path '*/feature_runtime*' | head -80; done
echo "== s08"; cat $B/exit.txt; echo; cat $B/ledger_ndpnet_20261008/receipt.json; echo; tail -3 $B/production.log | cut -c1-600
for s in 20261006 20261007; do for f in $(find $A -maxdepth 3 -path "*ledger_ndpnet_$s*" -name 'receipt.json'); do echo "== $f"; cat $f; echo; ls -la $(dirname $f); done; done
find $A $B -maxdepth 4 -name 'epoch32.ckpt' -o -maxdepth 4 -name 'training_config.json' -o -maxdepth 3 -name '*.sh' -o -maxdepth 3 -name 'windows.jsonl' -o -maxdepth 3 -name 'predict_ledger*.py' | head -40
