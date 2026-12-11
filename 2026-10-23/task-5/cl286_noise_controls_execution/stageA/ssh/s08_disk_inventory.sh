# CL286 read-only disk inventory (user request 2026-11-18): no delete, move or write; output to stdout only.
echo "=== nvidia-smi"; nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
echo "=== df"; date -Iseconds; df -h /mnt/evo; df -B1 /mnt/evo; df -h /home
T=/mnt/evo/thsxw; P=/home/thsxw/cl131
TF=+%Y-%m-%dT%H:%M:%S%z
TAB=$(printf '\t')
echo "=== top level ls"; ls -la --time-style=$TF $T
echo "=== du start $(date -Iseconds)"
DU=$(nice -n 19 ionice -c3 du -x -a -B1 --max-depth=2 --time --time-style=$TF $T); DURC=$?
echo "=== du end $(date -Iseconds) rc=$DURC entries=$(printf '%s\n' "$DU" | wc -l)"
echo "=== ALL depth<=2 entries >= 1e9 B: bytes<TAB>newest_mtime_in_subtree<TAB>type<TAB>own_mtime<TAB>path"
printf '%s\n' "$DU" | awk -F"$TAB" '$1>=1000000000' | sort -t"$TAB" -k3 | while IFS="$TAB" read s t p; do
  printf '%s\t%s\t%s\t%s\t%s\n' "$s" "$t" "$(stat -c %F "$p")" "$(date -d @$(stat -c %Y "$p") $TF)" "$p"; done
echo "=== depth<=2 DIRECTORIES whose basename matches void|restart|tmp|staging|phase_a|b0 (case-insensitive), any size"
printf '%s\n' "$DU" | while IFS="$TAB" read s t p; do
  test -d "$p" || continue
  b=$(basename "$p"); echo "$b" | grep -qiE 'void|restart|tmp|staging|phase_a|b0' && printf '%s\t%s\t%s\n' "$s" "$t" "$p"; done
echo "=== total of $T"; printf '%s\n' "$DU" | awk -F"$TAB" -v T="$T" '$3==T'
echo "=== formal ledger shard sizes (stat only): seed n_npz sum_bytes max_bytes; top 3"
for s in 20261006 20261007 20261008; do d=$P/formal_s$s/ledger
  find $d/w -name '*.npz' -printf '%s\n' | awk -v s=$s '{n++; t+=$1; if($1>m)m=$1} END{printf "%s %d %d %d\n", s, n, t, m}'
  find $d/w -name '*.npz' -printf '%s\n' | sort -n | tail -3 | tr '\n' ' '; echo
  stat -c '%s %n' $d/HEADER.json $d/LEDGER.jsonl; du -sB1 $d; done
echo "=== cl286 DATA / WORK"; du -sB1 /mnt/evo/thsxw/cl286_noise_controls_execution /home/thsxw/cl131/cl286_noise_controls_execution
date -Iseconds; echo === end
