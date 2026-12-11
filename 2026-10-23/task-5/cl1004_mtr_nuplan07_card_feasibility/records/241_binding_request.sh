export LC_ALL=C
date -Is; hostname; uname -m
if [ "$(date +%s)" -lt "$(date -d '2026-12-11 11:48:09+08:00' +%s)" ]; then
 echo CHECK_SKIPPED_MIN_SPACING
 exit 0
fi
p="$HOME/mtr_formal_241/evo_nas_s08_a0002"
c="$p/MTR_WOMD_S20261008_NAS.json"
sha256sum "$p/entry_evo/train_entry.py" "$p/entry_evo/entry_launcher.py"
src=$(python3 -B -c 'import sys,json;x=json.load(open(sys.argv[1]));f=x["fields"];print(f["unitraj_root"]["value"])' "$c")
printf 'WOMD_TRAINING_SOURCE %s\n' "$src"
for d in "$src/unitraj/models/mtr/ops/attention" "$src/unitraj/models/mtr/ops/knn"; do
 for f in "$d"/*_cuda*.so; do
  test -f "$f" || continue; sha256sum "$f"; file -Lb "$f"
  /usr/local/cuda-12.8/bin/cuobjdump --list-elf "$f" 2>&1 | head -8
 done
done
if test ! -f /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/train_entry.py; then
 echo CPU_IMPORT_NOT_RUN_NUPLAN_ENTRY_ABSENT
fi
for r in /mnt/evo/thsxw "$HOME" /var/tmp "$HOME/labdrive_home/mtr_formal" "$HOME/labdrive_home/mtr_formal/nuplan"; do
 if test -d "$r"; then printf '%s can_write=' "$r"; test -w "$r" && echo yes || echo no; fi
done
d="$HOME/mtr_formal_241/nas_s08_a0002"
if test -r "$d/s08_watch.log"; then tail -n 4 "$d/s08_watch.log"; fi
date -Is
