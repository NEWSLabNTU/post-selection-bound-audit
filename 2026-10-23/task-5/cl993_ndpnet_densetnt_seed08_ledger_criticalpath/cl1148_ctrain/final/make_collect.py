"""Build scripts/collect118_01.sh: after the C-train run ended, the evidence for the final delivery, read only except the folder cl1148_ctrain/final on 118. No table value is opened or printed: tables and META files are only hashed; printed logs are those check_silence.py went over."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; ten = (H / 'final/list_ten.py').read_text(encoding='utf-8'); assert 'PYEOF' not in ten
s = r'''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: evidence for the final C-train delivery. Read only except /home/thsxw/cl1148_ctrain/final. Table and META files are hashed, never opened. CPU only.
set -u
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1; F=$J/final; T=$J/tmp_diag; PY=/home/thsxw/cl820/cl823/venv/bin/python; grep -q ' ALL_END ' $J/full.log || { echo NOT_ENDED; exit 1; }; test -e $F && { echo EXISTS; exit 1; }; mkdir -p $F
echo "NOW $(date -Is)"; echo "== full.log"; cat $J/full.log | cut -c1-240
echo "== logs of the tables"; for f in $J/logs_full/{start_check,table,recompute,format,silence}*.log; do echo "-- $(basename $f)"; cat $f; done; echo "== stderr files with content"; for f in $J/logs_full/*.err; do test -s $f && echo "$(basename $f) $(wc -l < $f) lines"; done
echo "== check 2"; cat $J/cl1179/check2.log
echo "== digests of tables"; (cd $O/tables; sha256sum *; stat -c '%n %s %A' *)
(cd $O/pred; sha256sum */*/*.npz > $F/PRED_SHA256.txt); echo "PRED files $(wc -l < $F/PRED_SHA256.txt) list sha256 $(sha256sum < $F/PRED_SHA256.txt | cut -d' ' -f1)"; cat $J/logs_full/forward_*.log | grep '^PRED' | awk '{print $NF, $2"/"$3"/"$4".npz"}' | sort -k2 > $F/pred_logged.txt; wc -l < $F/pred_logged.txt
awk '{print $1, $2}' $F/PRED_SHA256.txt | sort -k2 > $F/pred_now.txt; awk 'NR==FNR{a[$2]=$1; next} {n++; if (a[$2]!="" && index($1, a[$2])==1) ok++; else print "OTHER", $2} END {print "logged against now: same", ok+0, "of", n}' $F/pred_logged.txt $F/pred_now.txt
echo "== forward time"; for m in densetnt ndpnet; do cat $J/logs_full/forward_$m.*.log | awk -v m=$m '$1=="PRED"{n+=$6; s+=$6*$8; i+=$6*$10; k++} END {printf "FORWARD %s files %d records %d forward_min %.1f ms_mean %.1f input_min_once %.1f\n", m, k, n, s/60000, s/n, i/60000/3}'; done
cat > $F/list_ten.py <<'PYEOF'
@@TEN@@PYEOF
export CL1148_SET=full_v1 TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
cd $T; for i in 0 1 2 3 4 5 6 7; do nice -n 19 $PY -B $F/list_ten.py $i 8 > $F/ten_$i.txt 2> $F/ten_$i.err & done; wait; echo "== records only the pack shows"; cat $F/ten_?.txt; cat $F/ten_?.err | tail -5
df -B1 --output=avail,target / /mnt/renegade; du -sb $O | cut -f1; tmux ls
'''.replace('@@TEN@@', ten)
(H / 'scripts/collect118_01.sh').open('xb').write(s.encode()); print('written', len(s))
