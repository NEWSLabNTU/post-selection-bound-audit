nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== candidate disks outside /home"
for d in /mnt/toshiba /mnt/toshiba/thsxw /var/tmp; do
  test -e $d && echo "present $d $(stat -c '%U %A' $d) writable=$(test -w $d && echo yes || echo no)" || echo "absent $d"
done
ls -l /mnt/toshiba 2>/dev/null | cut -c1-150 | head -30
echo "== device kinds"
lsblk -d -o NAME,ROTA,SIZE,MODEL | cat
echo "== who holds the training cache"
readlink -f /mnt/evo/thsxw/womd_train/cache_v2
echo "== training side: what cl268_trbias and converted_v2 hold (top names only)"
ls /mnt/evo/thsxw/womd_train/cl268_trbias | head -30
ls /mnt/evo/thsxw/womd_train/converted_v2 | head -5; ls /mnt/evo/thsxw/womd_train/converted_v2 | wc -l
echo "== training-side ledgers or noise packages: names matching, depth 3, label-free search by directory name"
find /mnt/evo/thsxw/womd_train -maxdepth 3 -type d \( -iname '*ledger*' -o -iname '*noise*' -o -iname '*phase_b*' -o -iname 'cache' \) 2>/dev/null | head -30
find /home/thsxw/womd_training /home/thsxw/cl436_womd_reader/rehearsal_d -maxdepth 3 -type d \( -iname '*ledger*' -o -iname '*noise*' -o -iname '*phase_b*' \) 2>/dev/null | head -30
echo "== stored dev29 rehearsal"
R=/home/thsxw/cl436_womd_reader/harness_29/rehearsal_real
sha256sum $R/REHEARSAL_EVIDENCE.json
ls $R
echo "== sizes of the 600-scene stand-in cohort of supplement 10"
du -sh /home/thsxw/cl436_womd_reader/t32/cohorts/large600/cohort/*/ /home/thsxw/cl436_womd_reader/t32/cohorts/large600/cohort/noise/*/*/ 2>/dev/null
du -sh /home/thsxw/cl436_womd_reader/t32/runs/large600
