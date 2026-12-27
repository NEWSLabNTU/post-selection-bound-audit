nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: the four passes of shard 17 (aab9520c), after the owner allowed the read of the 06 weight folder. Own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
date -Is
cd "$D"
sha256sum -c SUMS
test ! -e ALLOW_17.txt; test ! -e s17; test ! -e chain17.sh
grep -q 'S18 rc=0' chain.log || { echo "REFUSED: shard 18 has not ended well"; exit 2; }
if tmux -S "$D/tmux" has-session -t k11_four17 2>/dev/null; then echo "REFUSED: session exists"; exit 2; fi
base32 -d > ALLOW_17.txt <<'PAYLOAD'
5C2J72FUUPSLVOXFTSUONHFM4S6JV2FPTXTZVBHFR2P6RL45566IYMRQGI3C2MJSFUYTSIBSGM5DIMHPXSEOLD5Q4WGJPZUXW3UZPNHPXSE6NFFW4WELB354
RTT2PEPHUCKO7PEIGEY67PEJ5GAJBZNNS7S23GHGUGR6HAECBIFOLBMB5CXLRZMPVLUK7OZAGI2DGIHEXCFCAL3NNZ2C6ZDJONVTCL3UNBZXQ5ZPMNWDCMJW
G5PW4ZDQNZSXIX3SMVYGKYLUGI2DGL3XMVUWO2DUOMXTEMBSGYYTAMBWEDUL7GPEXCAOJOFK46N25ZN5SXX3ZDHHSSUONHNF5C3ZDZ5MVQQDCNZA46EYPZ42
QTSZXG7JQGG6HAEC5C7ZTZUYV7SZXG7HVKL6NDEH4S52J2FOX7UZPLXFTWL6PGUE5GAZPZV4R7X3ZDHIRSB6LG5U4S4I3ZUJVHS2JJ7FRCYORL5F46N25ZN5
SXSLXJPFUSLOHAECBLTJ3IPEXO3O7PE25C23P2FXSHSYTDPGUC4ORP4Z4S533ZU5QPUYPDPHTKCONEMY5CTID354RTU2DO7EXCHCATRSEAYDMIHFR2P6TG5W
4W4YLZF5TTSLRGXIV2YOLPMV46NIJZURTDUKNAPHTO4OLEEM566IZZFZT7SLRDXFQ2MSAMBWEDTK3I7FXSH6RNFG42OKZZUXW3TITAHHSSUONHMD5GDY3Z42
QTTJDGHIU2A6PG5Y4WIIZ354TPSLXO7EXWK6JOEA4WSIJZFYRXSZBDHFWCY6LAM44S4IXZUKUXSZDCXPXSGOJOEN5C3ZDY4AQIFOLBNW4S6ZTZ4FU7SZXG7H
VKL6NDEH4S52J354RBQWCYRZGUZDAY7PXSE6JOEN4WHZR354TLSZXG7JQGG6HAEB4S4KLZVAXTUK5PXHXWXOHAEB4WC2LZMPUPS23F7IRKBOJOEN42KLTY4A
QHTIZCPFVWL6RCUC42XZJ2F6QPRYBAPFQGNOLLUM4WYLDZMBTTRYBAQK
PAYLOAD
echo "7c87f56a9c288ddd5a48aca3472b8aa3ecf1f3a86fc4c75e875244386d402f51  ALLOW_17.txt" | sha256sum -c -
# the owner's condition: the weight must be the one the original N2 06 job recorded and the one the formal 06 ledger recorded, or nothing runs
cat > code/weight17.py <<'PY'
import hashlib, json, re, sqlite3, sys
from pathlib import Path
M = Path('/mnt/disk1/thsxw'); J, E, W = M / 'cl1180_ndpnet_n1zero243', M / 'ndpnet_densetnt_evalprep_20261203', M / 'cl1167_ndpnet_repeat243/weights/20261006'
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def recorded(p):
    db = sqlite3.connect(f'file:{p}?mode=ro', uri=True); return json.loads(db.execute("SELECT value FROM metadata WHERE key='checkpoint_sha256'").fetchone()[0])
c = json.loads((J / 'switch_n2_06/config_N2_06.json').read_text())['seeds']['20261006']; launch = (E / 'RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh').read_text()
got = H(W / 'epoch32.ckpt'); want = {'N2 06 job, config': c['weight_sha256'], 'N2 06 job, shard 17 file': recorded(J / 'runs/N2_20261006_s17_20261215T131210_a1/N2_0.sqlite'),
     'formal 06, launch script': re.search(r'^CK=([0-9a-f]{64})$', launch, re.M).group(1), 'formal 06, receipt': json.loads((E / 'ledger_ndpnet_20261006/receipt.json').read_text())['checkpoint_sha256'], 'formal 06, ledger': recorded(E / 'ledger_ndpnet_20261006/predictions.sqlite')}
print('WEIGHT_FILE', got)
for k, v in want.items(): print('RECORD', k, v, 'SAME' if v == got else 'DIFFERENT')
t = H(W / 'training_config.json'); same_t = f"'{t}' \"$N/training_config.json\"" in launch; print('TRAINING_CONFIG', t, 'SAME' if same_t else 'DIFFERENT', 'as in the formal launch script')
good = c['weight'] == str(W / 'epoch32.ckpt') and all(v == got for v in want.values()) and same_t; print('WEIGHT17', 'PASS' if good else 'FAIL'); sys.exit(0 if good else 3)
PY
"$PY" -I -B code/weight17.py | tee weight17.log
tail -1 weight17.log | grep -qx 'WEIGHT17 PASS' || { echo "REFUSED: the weight is not the recorded one, nothing started"; exit 3; }
cat > chain17.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN17_START
$PY -B code/run4.py $D s17 > s17.log 2>&1; rc=$?
tail -1 s17.log >> chain.log; step "CHAIN17_END rc=$rc"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_four17 -c "$D" "bash $D/chain17.sh"
sleep 4
tail -2 chain.log; cut -c1-300 s17.log
date -Is
