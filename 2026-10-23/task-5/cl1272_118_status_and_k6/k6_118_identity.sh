set -eu
date -Is
df -B1 /home/thsxw /mnt/renegade
v=/home/thsxw/cl820/cl823/venv
n=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
sha256sum "$n/windows.jsonl"
readlink -f "$v/bin/python"
sha256sum "$v/bin/python"
for d in "$v"/lib/python*/site-packages/numpy-*.dist-info; do
  if test -f "$d/RECORD"; then
    sha256sum "$d/RECORD" "$d/METADATA"
    grep '^Version:' "$d/METADATA"
  fi
done
for p in /home/thsxw/womd_recv_v1/{densetnt,ndpnet,reader_check/cl1257_main} /mnt/renegade/thsxw/{womd_recv_v1/densetnt,womd_recv_v1/ndpnet,cl1137_reader_real_inputs/k31_a.jsonl,cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl} "$n/indexes/cache/WINDOWS.jsonl"; do
  if test -e "$p"; then stat -c '%n %F %s' "$p"; else printf 'NOT_VISIBLE %s\n' "$p"; fi
done
date -Is
