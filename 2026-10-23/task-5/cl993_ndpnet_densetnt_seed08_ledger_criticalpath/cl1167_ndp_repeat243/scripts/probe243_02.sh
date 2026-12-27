nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1167 section 2 on 243, read only: entry files, run scripts, environment, space. Only the two released folders.
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; B=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
date -Is; ls -la $A/entry $A/sources $A/sources/ndpnet $A/sources/ndpnet/formal $A/sources/shared $A/native_v1 $B/native_v1 $B/weights $A/ledger_ndpnet_20261006 $B/ledger_ndpnet_20261008 | cut -c1-160; ls $A/native_v1/payloads | head -3; ls $A/native_v1/payloads | wc -l
echo "== run_exact.sh"; cat $B/run_exact.sh; echo "== batch1"; cat $A/RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh; echo "== env"; cat $A/prepare_ndp06_env_243.sh
sha256sum $A/entry/*.py $A/entry/*.pb $A/sources/ndpnet/formal/*.py $A/sources/shared/*.py $A/native_v1/windows.jsonl $B/native_v1/windows.jsonl $B/weights/* 2>/dev/null
$A/venv/bin/python -c 'import sys,torch,numpy,torch_geometric,torch_cluster; print(sys.version.split()[0], torch.__version__, numpy.__version__, torch_geometric.__version__, torch_cluster.__version__, torch.version.cuda)' 2>&1 | tail -2
