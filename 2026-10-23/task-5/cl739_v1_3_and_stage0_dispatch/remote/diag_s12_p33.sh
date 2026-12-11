nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/cl131/planted_signal_cl739/s12_final2
date -Iseconds
grep -E '^CHECK (P33|P28R.(hang|sigblock))|^FAIL:|^Ran |^FAILED' logs/tests_supp11.log
for f in tmp/cl739t_*/p33r5*.stderr; do
  if test -f "$f"; then echo "$f"; tail -12 "$f"; fi
done
