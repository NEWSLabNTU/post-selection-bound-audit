# read-only: the shape of the INDEX files of rehearsal 04
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/home/thsxw/wf_p7_cl1020/rehearsal_cl1162_04/run/real_released_place/p7/sets
find $S/s08_full_actions $S/s08_N2_a1 $S/s08_reference_xy30 -type f | sed "s#$S/##" | sort
for i in $(find $S -path '*s08_*' -name INDEX.json | sort); do echo "== ${i#$S/}"; head -c 700 $i; echo; done
echo READ_OK
