# 243, research 11: table one over the whole formal 07 ledger (6f176f41, section 2), after the owner allowed the read of its folder. CPU, read-only input, own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR=$D/out
date -Is
cd "$D"
sha256sum -c SUMS
test ! -e ALLOW_07.txt; test ! -e code/weight07.py; test ! -e out/ledger_20261007_full.json; test ! -e chain07.sh
# the condition of the owner: the weight the 07 ledger records must be the one the zero-amplitude job's config records for 07, or nothing more is read
cat > code/weight07.py <<'PY'
import json, sqlite3, sys
from pathlib import Path
J = Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'); L = Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007')
c = json.loads((J / 'code/config_N1_02.json').read_text())['seeds']['20261007']; want = c['weight_sha256']
db = sqlite3.connect(f'file:{L}/predictions.sqlite?mode=ro', uri=True); m = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}; r = json.loads((L / 'receipt.json').read_text())
got = {'ledger metadata': m['checkpoint_sha256'], 'ledger receipt': r['checkpoint_sha256']}
print('CONFIG N1 07', want, 'ledger folder in the config is this one', c['formal'] == str(L))
for k, v in got.items(): print('RECORD', k, v, 'SAME' if v == want else 'DIFFERENT')
good = all(v == want for v in got.values()) and c['formal'] == str(L) and m['seed'] == r['seed'] == 20261007
print('WEIGHT07', 'PASS' if good else 'FAIL', 'seed', m['seed']); sys.exit(0 if good else 3)
PY
"$E/venv/bin/python" -I -B code/weight07.py > weight07.log 2>&1 || { cat weight07.log; echo "STOPPED: the weight condition is not met, the ledger is not read"; exit 3; }
cat weight07.log
tail -2 chain.log
base32 -d > ALLOW_07.part <<'PAYLOAD'
5C2J72FUUPSLVOXFTSUOPJ4R46QJJ354RAYTD354RHX3ZCCDNRQXKZDFEBBW6ZDF566ITZF4TLUK7HPHTKCOLDU75CXZ3354RTS23GHGUGR6JOUOEAZDAMRW
FUYTELJSGAQDAMJ2GAZDUMZT566IRZU4VTTJZOXGS63OTEU7566ITY4AQIFORA4M42M27354TLUK7O7IUGUONDEH4S52IICTKVIFAX2LIVMUCTRRGFPTENBT
L5HEIUCOIVKF6VCBIJGEKUZSL4ZDAMRWGEZDEMBONVSO7PEIGZTDCNZWMY2DD354RHTZVBHIV276TF5O4WOZPZVSUHTJZCPFRCLSAMBXEDTK3I7FXSH6RNFG
42OKZZUJQDSZZKHHTOXOLPMV566IZZ5HSHT2BFHPXSEDCMPPXSE6LAM44WOKR2FPXPSLTC7FRGG67PEM5CX3P2FUT7ULJI7EXK5OLLU24OAIECQK4WCYD2FO
XDSY7KXIV65SAMRUGMQOJOEKEAXWQ33NMUXXI2DTPB3S63TEOBXGK5C7MRSW443FORXHIX3FOZQWY4DSMVYF6MRQGI3DCMRQGNPXGMBXL4ZDAMRWGEZDCMBP
NRSWIZ3FOJPW4ZDQNZSXIXZSGAZDMMJQGA3SB2F7THSLRAHEXCVOPG5O4W6ZL354RTTZJKHGTWS6LAM25CQ2RZFYQDRYBAXIX6M6NGFP5CX3X2FBVDTIZB7E
XOSO7PEIGZTDCNZWMY2DD354RHUK5P7JS6XOLHMX46NIJ2MBS7TLZD7PXSGORDED4WN3JZFYRXTITKPFUST6LCFQ5CX2LZ43V3S33FPEXOS6LJEW4OAIECXG
TWQ6JO5W566JV2FPXPSLTC7FRGG6NIFY5C7ZTZF3XXULJJXGTSWORLVQ4W6ZLZ42QTTJ3A7JQ6G6NEMY5CTID354RTU2DO7EXCHOTG5W4W4YLZF5TTSLRGXJ
QWG6PPNO5GDYYIBQG4QONCMA5CXLBZ42QTTZXOHFSCGO7PE34S4I3ZMQRTS3BMPFQGOOJOEL42FKLZMRRLX3ZDHEXCG6RL534OAIECXFQW3OJPMZ46C2P2FP
XPUKDKHGRSD6JO5E4S4I3ZMPTDRYBAXHVSWCAMZA5CFIFZ4FU7SL3IHIV62OPGUE566IYYJQGUQONFFW4WH2HY4AQFFTMIDBGAZSBZMPSHSY7N7FSCHOPG5U
42HKLZMQV7SYVKHDQCBAU===
PAYLOAD
echo "8a439a22e5f2b2616e60e466a9614157cca2e4283bd0cb6ec240f61fcdb9a4f0  ALLOW_07.part" | sha256sum -c -
if [ ! -e ledger_20261007.log ]; then
  mv ALLOW_07.part ALLOW_07.txt
  echo "$(date -Is) ALLOW_07 placed before the chain reached 07: the chain reads the whole ledger" >> chain.log
else
  mv ALLOW_07.part ALLOW_07.txt
  cat > chain07.sh <<'CHAIN'
nice -n 10 ionice -c 2 -n 7 $1/venv/bin/python -B code/tables5.py ledger 20261007 out/ledger_20261007_full.json 8 > ledger_20261007_full.log 2>&1
rc=$?
echo "$(date -Is) LEDGER07_FULL rc=$rc" >> chain.log
CHAIN
  tmux -S "$D/tmux" new-session -d -s k11_tables07 -c "$D" "bash $D/chain07.sh $E"
fi
tail -2 chain.log
date -Is
