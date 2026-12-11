#!/usr/bin/env bash
nvidia-smi
set -euo pipefail
date -Is
id="$(nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,mig.mode.current,name --format=csv,noheader)"
printf 'GPU1 observed: %s; expected: full A100 and MIG disabled\n' "$id"
[[ "$id" == *Disabled* && "$id" == *A100* ]] || exit 41
uuid="${id%%,*}"
pids="$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader,nounits)"
printf 'GPU processes observed:\n%s\nExpected: no GPU1 user.\n' "$pids"
if printf '%s\n' "$pids" | grep -Fq "$uuid"; then exit 42; fi
w=/tmp3/thsxw_wf/womd_v1
f=/tmp3/thsxw_wf/formal_v3_2
cd "$w/receipts/root_record"
sha256sum -c <<'EOS'
d20b954031c9bcb6eafb4efe9adaa25f9d679f5a1200346b9a1949cb33581d6e  PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK_r2.md
7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350  ROOT_RECORD_WOMD_LZF_v2.json
8f2515b8edfdeb4d0521c03880866adda047a318b2de7cbec6dc7ac088057013  SEGMENT_INDICES_v1.json
a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1  ACCEPTANCE_BASIS_v2.txt
EOS
sha256sum -c <<'EOS'
84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955  /home/thsxw/wf_train/entry/train_entry.py
6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json
0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261007-v1.json
c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b  /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
EOS
if [ -e "$w/train/womd-s20261006-v1-readcheck" ] || [ -e "$w/configs/womd-s20261006-v1-readcheck.json" ]; then
  printf '%s\n' 'Existing planned target: stop and preserve.'
  exit 43
fi
printf '%s\n' FORMAL_BASELINE_LAUNCHER_INVENTORY
ls -la -- "$f"
printf '%s\n' WOMD_TARGET_INVENTORY
ls -la -- "$w"
printf '%s\n' CL992_T1_PREFLIGHT_OK
