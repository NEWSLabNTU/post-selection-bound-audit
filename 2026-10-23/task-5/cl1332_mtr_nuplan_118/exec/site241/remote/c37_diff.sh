nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=$HOME/cl829_mtr_scoring/site_20261225
norm() { grep '^PASS' "$1" | sed 's/{.*//; s/\[.*//; s/[0-9]\{4,\}//g' | cut -c1-110 | sort; }
norm $W/small_s06_b.log > $W/n_small.txt; norm $W/full_s06.log > $W/n_full.txt
wc -l $W/n_small.txt $W/n_full.txt | head -2
echo "--- only in small"; comm -23 $W/n_small.txt $W/n_full.txt
echo "--- only in full"; comm -13 $W/n_small.txt $W/n_full.txt
echo "--- run lines"; head -n 5 $W/small_s06_b.log | cut -c1-300; echo; head -n 8 $W/full_s06.log | cut -c1-300
echo C37_END
