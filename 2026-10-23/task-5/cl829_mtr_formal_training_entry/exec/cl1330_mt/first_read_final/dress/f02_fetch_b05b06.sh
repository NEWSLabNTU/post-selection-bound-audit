nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
for d in /home/thsxw/cl1341_first_read_b05 /mnt/evo/thsxw/cl1341_first_read_b06; do
  echo "== $d"; cut -c1-160 $d/probe/console.txt
  echo "$(basename $d) cases $(grep -c ' rc ' $d/probe/console.txt) of them rc 0: $(grep -c ' rc 0 ' $d/probe/console.txt)"
  grep -H "FAIL" -A2 $d/probe/*.txt | sed "s#$d/probe/##" | cut -c1-200
done
echo "== the same program in both, and the one the label-free pass uses"
diff -rq /home/thsxw/cl1341_first_read_b05/code /mnt/evo/thsxw/cl1341_first_read_b06/code && echo "code of b05 and b06: no difference"
diff -rq /home/thsxw/cl1341_first_read_b05 /mnt/evo/thsxw/cl1341_first_read_b06 -x probe -x kit.tar.gz
diff -rq /mnt/evo/thsxw/cl1341_first_read_b06/code /home/thsxw/mtr_womd_first_read_3/code && echo "code of b06 and mtr_womd_first_read_3: no difference"
echo "== labels of b05"; cat /home/thsxw/cl1341_first_read_b05/probe/labels.txt | cut -c1-220
echo "== chain"; cat /home/thsxw/mtr_womd_label_free_3/chain.txt
echo "== count"; cat /home/thsxw/cl1341_cv_rules_count/count.txt
