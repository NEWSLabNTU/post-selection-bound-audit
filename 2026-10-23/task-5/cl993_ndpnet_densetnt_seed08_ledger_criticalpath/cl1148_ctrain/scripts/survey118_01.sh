nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: what the training side of both models looks like on 118. Lists names and sizes, prints code lists and the first
# lines of the member lists (ids only). Opens no sqlite, no pack, no weight. Writes nothing.
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202; C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202; P=/mnt/renegade/ndpnet_densetnt_dense_packs_20261202; N=/home/thsxw/ndpnet_womd_prep_20261202; M=/mnt/renegade/thsxw
date -Is
echo "== cohort"; find "$C" -type f -printf '%s %p\n' | sort -k2 | head -60; echo "files $(find "$C" -type f | wc -l)"
echo "== dense dir (no weights)"; find "$D" -maxdepth 3 -type f \( -name '*.py' -o -name '*.json' -o -name '*.sh' \) -printf '%s %p\n' | sort -k2 | head -80
echo "== dense packs"; find "$P" -type f -printf '%s %f\n' | sort -k2 | head -4; find "$P" -type f | sed 's/.*\.//' | sort | uniq -c
echo "== ndp prep dir"; find "$N" -maxdepth 4 -type f \( -name '*.py' -o -name '*.json' -o -name '*.sh' -o -name '*.jsonl' \) -printf '%s %p\n' | sort -k2 | head -80
echo "== renegade thsxw"; find "$M" -maxdepth 3 -type d | sort | head -40
echo "== ndp store"; find "$M" -name 'training-*.sqlite' -printf '%s %p\n' | sort -k2 | head -3; find "$M" -name 'training-*.sqlite' | wc -l
echo "== order heads"; for f in $(find "$C" "$N" "$D" -maxdepth 4 -name 'order_2026100*.jsonl' | sort); do echo "$f $(wc -l < "$f")"; head -2 "$f" | cut -c1-260; done
df -B1 --output=avail,target / /mnt/renegade
