nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225
date -Is
for f in copy.log index_all.log small_s06_b.log; do echo "FILE $f $(sha256sum $W/$f | cut -c1-64)"; done
grep "COPY\|DONE\|SAME\|DIFF\|space" $W/copy.log | cut -c1-300 | tail -20
echo "== index"; cat $W/index_all.log | cut -c1-300
echo "== small"; grep -v "^PASS R03\|^PROGRESS" $W/small_s06_b.log | cut -c1-260; echo "R03 $(grep -c '^PASS R03 refused' $W/small_s06_b.log)"
echo F01_END
