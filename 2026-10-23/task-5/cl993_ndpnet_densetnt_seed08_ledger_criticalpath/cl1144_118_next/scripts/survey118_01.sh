nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1144: read-only survey of 118 (attributes, sizes, digests of my own two job folders). Writes nothing, starts and signals nothing.
# Paths: the two job folders, /mnt/renegade and the NAS mount named in the dispatch. No training file or label is opened.
set -u
J=/home/thsxw/dense_n1zero118_20261213; K=/home/thsxw/dense_s0pre118_20261213; D=/mnt/renegade; L=/home/thsxw/labdrive_home
echo "NOW $(date -Is) USER $(id -un) UID $(id -u) GROUPS $(id -Gn)"
echo "== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
echo "== df"
for p in / /home/thsxw "$D" "$L"; do echo "DF $p $(timeout 30 df -B1 --output=source,fstype,size,used,avail,pcent,target "$p" | tail -1)"; echo "DFI $p $(timeout 30 df -i --output=itotal,iused,iavail "$p" | tail -1)"; done
echo "== mounts"; grep -E " (/|/mnt/renegade|/home/thsxw/labdrive_home) " /proc/mounts
echo "== owner and access bits (the test asks the kernel, no probe file)"
for p in / /home /home/thsxw "$D" "$D"/thsxw "$D"/ndpnet_densetnt_dense_packs_20261202 "$L" "$L"/ndpnet_densetnt_evalprep_20261203; do
  if [ -e "$p" ]; then w=no; [ -w "$p" ] && w=yes; echo "PERM $p $(stat -c '%U:%G %a' "$p") writable_by_me $w"; else echo "PERM $p absent"; fi
done
echo "== quota"; command -v quota >/dev/null && timeout 20 quota -s 2>&1 | head -5 || echo "no quota command"
echo "== top level of $D"; ls -la --time-style=long-iso "$D" | cut -c1-160
echo "== $D/thsxw"; ls -la --time-style=long-iso "$D/thsxw" 2>&1 | cut -c1-160
for p in "$D"/thsxw "$D"/ndpnet_densetnt_dense_packs_20261202; do timeout 200 nice -n 19 du -x -B1 -d2 "$p" 2>/dev/null | sort -rn | head -25 | sed 's/^/DU /'; echo "DU_RC ${PIPESTATUS[0]} $p"; done
echo "== NAS folder of this line"; timeout 60 ls -la --time-style=long-iso "$L" 2>&1 | head -40 | cut -c1-160; timeout 60 ls -la --time-style=long-iso "$L/ndpnet_densetnt_evalprep_20261203" 2>&1 | head -40 | cut -c1-160
for p in "$J" "$K"; do echo "== sizes $p"; nice -n 19 du -x -B1 -d2 "$p" | sort -rn | head -45 | sed 's/^/DU /'; done
echo "== files, zero job: digest of every file except the databases"
find "$J" -type f ! -name '*.sqlite' ! -name '*-journal' ! -name job.log ! -name 'timing.jsonl' -printf '%s %p\n' | sort -k2 | while read -r s p; do echo "FILE $s $(nice -n 19 sha256sum "$p" | cut -c1-64) ${p#"$J"/}"; done
echo "== databases and logs, zero job (size only)"; find "$J" -type f \( -name '*.sqlite' -o -name '*-journal' -o -name job.log -o -name timing.jsonl \) -printf 'SIZE %s %P\n' | sort -k3
echo "== files, S0 job"; find "$K" -type f -printf '%s %p\n' | sort -k2 | while read -r s p; do echo "S0FILE $s $(nice -n 19 sha256sum "$p" | cut -c1-64) ${p#"$K"/}"; done
echo "== job"; tmux has-session -t "=dense_n1zero118" 2>/dev/null && echo "SESSION dense_n1zero118 up"; echo "DONE_SHARDS $(ls "$J/done" | grep -c _s)"; tail -2 "$J/job.log" | cut -c1-300
echo "END $(date -Is)"
