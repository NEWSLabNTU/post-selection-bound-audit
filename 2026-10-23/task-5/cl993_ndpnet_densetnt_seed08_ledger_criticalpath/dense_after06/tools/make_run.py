"""Build scripts/compare118_<06|07|08>_01.sh: the one pass of compare_main_133.py for a seed on 118, in server tmux, and scripts/compare_state118_<..>.sh (read only). Usage: make_run.py <06|07|08>"""
import base64, hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; s2 = sys.argv[1]; seed = '202610' + s2; b = (H / 'code/compare_main_133.py').read_bytes(); d = hashlib.sha256(b).hexdigest(); assert d.startswith('6435a53b') and b'\r' not in b
BIN = {'06': '0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d', '07': '35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52', '08': '64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9'}[s2]
R = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay'
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1175 section 3 item 1 with the release CL1181: one pass over the 133 first-30-frames file of seed {seed} on the lab drive, its digest and the row comparison in the same pass. Processor only, lowest priority, no labels. Writes only $M/compare133_{seed}. Deletes nothing.
set -eu; M=/home/thsxw/dense_main118_20261214; Z=/home/thsxw/dense_n1zero118_20261213; R={R}; W=$M/compare133_{seed}; date -Is
[ "$(ls $M/done | grep -c '^{seed}_s')" = 12 ] || {{ echo "REFUSED: seed not complete"; exit 1; }}; grep -q " /home/thsxw/labdrive_home fuse.sshfs " /proc/self/mounts || {{ echo "REFUSED: lab drive not mounted"; exit 1; }}
test -e $W && {{ echo "REFUSED: $W exists"; exit 1; }}; if pgrep -u "$(id -u)" -f compare_main_133.py > /dev/null; then echo "REFUSED: a comparison is running"; exit 1; fi; [ "$(stat -c %s $R/densetnt_{seed}_first30.bin)" = 9676711982 ] || {{ echo "REFUSED: size of the .bin"; exit 1; }}
mkdir $W; cd $W; base64 -d > compare_main_133.py <<'B64'
{base64.encodebytes(b).decode()}B64
echo "{d}  compare_main_133.py" | sha256sum -c --quiet && echo DIGEST_OK
cat > run.sh <<'RUN'
cd {"$W"}; date -Is; CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B compare_main_133.py {seed} {"$M"} {"$Z"}/shards /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl {"$Z"}/entry {"$R"}/densetnt_{seed}_first30.bin {BIN} {"$R"}/densetnt_{seed}_windows.jsonl {"$W"}/out; echo "COMPARE_END $? $(date -Is)"
RUN
tmux new-session -d -s after{s2}_cmp "M=$M Z=$Z R=$R W=$W bash run.sh > run.log 2>&1"; sleep 5; cat run.log; tmux ls; date -Is
'''
(H / f'scripts/compare118_{s2}_01.sh').open('xb').write(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), f'compare118_{s2}_01.sh')
u = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: state and result of the comparison of seed {seed}
W=/home/thsxw/dense_main118_20261214/compare133_{seed}; date -Is; cat $W/run.log | cut -c1-200; p=$(pgrep -u "$(id -u)" -f compare_main_133.py | head -1); [ -n "$p" ] && grep rchar /proc/$p/io; grep -q COMPARE_END $W/run.log && {{ cat $W/out/result.json; echo; sha256sum $W/out/*; wc -l $W/out/over.csv; head -30 $W/out/over.csv; }}
'''
(H / f'scripts/compare_state118_{s2}.sh').open('xb').write(u.encode()); print(hashlib.sha256(u.encode()).hexdigest(), f'compare_state118_{s2}.sh')
