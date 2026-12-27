# Read-only: where the superseded float32 0.1 m results of seed 07 still lie (139 disk, 133 disk, NAS), and whether the old queue's
# seeds 06/08 ever wrote a 0.1 m segment. Names, counts, sizes; the HOLD files; opens no shard.
echo "OLD07 $(date -Iseconds) $(hostname)"
for d in /var/tmp/thsxw_mtr_womd07_139_noise_20261212 /var/tmp/thsxw_mtr_womd07_133_20261211 /var/tmp/thsxw_mtr_womd07_133_noise_20261212 /var/tmp/thsxw_mtr_womd0[68]_1[0-9]*_noise_20261212 /mnt/wd/thsxw/thsxw_mtr_womd0[678]_1[0-9]*_noise_20261212; do [ -d "$d" ] || continue
  echo "DIR $d -> $(readlink -f "$d")"; for n in "$d"/noise*; do [ -e "$n" ] || continue; echo "  SUB $n files $(find "$n" -type f 2>/dev/null | wc -l) shards $(find "$n" -type f -name '*.npz' 2>/dev/null | wc -l) bytes $(du -sb "$n" 2>/dev/null | cut -f1)"; ls -1 "$n" | head -20 | sed 's/^/    /'; done; done
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; [ -d $N ] && for n in $N/*noise* $N/*void* $N/*VOID* $N/*superseded*; do [ -d "$n" ] && echo "NAS $n: $(ls -1 "$n" | tr '\n' ' ' | cut -c1-300)"; done
echo READ_OLD07_END
