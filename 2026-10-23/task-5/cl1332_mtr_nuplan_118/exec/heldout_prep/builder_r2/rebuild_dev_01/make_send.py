# -*- coding: utf-8 -*-
"""registration of this rebuild, the pack and the launch script for 241"""
import datetime, hashlib, io, json, tarfile
from pathlib import Path
H = Path(__file__).resolve().parent
T5 = H.parents[4]
E = T5 / 'cl829_mtr_formal_training_entry/exec'
sha = lambda b: hashlib.sha256(b).hexdigest()
own = T5 / 'cl1345_ndp_t1_cl176_coordinator_20261225/OWNER_MTR_NUPLAN_FOUR_ITEMS_20261225.txt'
jud = T5 / 'cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md'
facts = (E / 'mtr_heldout_prep_20261212/pkg/FACTS_dev.json').read_bytes()
assert sha(facts) == '37cfe3cd29d4793f961fc3b9b9859422988754aedef25ff541346f9695f61f4e'
reg = dict(json.loads((E / 'mtr_heldout_prep_20261212/pkg/REGISTRATION_dev.json').read_text(encoding='utf-8')), recorded=datetime.datetime.now().astimezone().isoformat(timespec='seconds'), selections=['all'],
           dispatch='JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md section 3 item 1, agreed by the owner 2026-12-25 18:27', dispatch_sha256=sha(jud.read_bytes()), owner_sha256=sha(own.read_bytes()),
           program_sha256=sha((H.parent / 'build_inputs_split_r2.py').read_bytes()), scope='full rebuild of the 2,915 development windows with the second revision of the held-out builder; frames after the anchor are zeroed in memory and never written; no label is read')
R = (json.dumps(reg, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')
with open(H / 'REGISTRATION_dev_r2.json', 'xb') as f: f.write(R)
files = {'ACCEPTANCE_PLAN_REBUILD_DEV_01.md': H / 'ACCEPTANCE_PLAN_REBUILD_DEV_01.md', 'build_inputs_split_r2.py': H.parent / 'build_inputs_split_r2.py', 'check_rebuild.py': H / 'check_rebuild.py', 'REGISTRATION_dev_r2.json': H / 'REGISTRATION_dev_r2.json',
         'check_split_build.py': E / 'mtr_heldout_prep_20261212/tools/check_split_build.py', 'ledger_06.py': E / 'eval_4090_production_20261212/tools/ledger_4090_r2.py', 'ledger_07.py': E / 'cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py'}
data = {k: p.read_bytes() for k, p in files.items()}
assert sha(data['check_split_build.py']) == 'bc54b254d7e50fb01faee581082d55d8c63ae0bebf10e42300d0de53c86cd981' and sha(data['build_inputs_split_r2.py']) == 'e80b51eecb6f267ada9f88d561a78478f384aeaa9bb689899a476a59ae630b11'
sums = ''.join('%s  code/%s\n' % (sha(b), k) for k, b in sorted(data.items()))
with open(H / 'PRE_RUN_SHA_rebuild_dev_01.txt', 'x', encoding='utf-8', newline='\n') as f: f.write(sums)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for k, b in sorted(data.items()):
        i = tarfile.TarInfo('code/' + k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
pack = buf.getvalue()
hexed = '\n'.join(pack.hex()[i:i + 120] for i in range(0, 2 * len(pack), 120))
s = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
date -Is
A=$(df -BG --output=avail /home/thsxw | tail -1 | tr -dc 0-9); echo "avail $A GiB"
[ "$A" -ge 237 ] || { echo "REFUSED: space"; exit 7; }
D=/home/thsxw/cl829_mtr_scoring/site_20261225/rebuild_r2
test ! -e $D
mkdir $D
cd $D
xxd -r -p > pack.tar.gz <<'EOF_P'
%(hexed)s
EOF_P
echo "%(psha)s  pack.tar.gz" | sha256sum -c --quiet
tar -xzf pack.tar.gz
cat > SUMS <<'EOF_S'
%(sums)sEOF_S
sha256sum -c --quiet SUMS; echo "FILES_OK $(wc -l < SUMS)"
cp -r /home/thsxw/cl829_mtr_input_split_r1/package package
chmod -R u+w package
cp code/build_inputs_split_r2.py package/tools/build_inputs_split_r2.py
cp code/REGISTRATION_dev_r2.json package/tools/REGISTRATION_dev_r2.json
cat > run_rebuild.sh <<'EOF_R'
D=/home/thsxw/cl829_mtr_scoring/site_20261225/rebuild_r2
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
O=/home/thsxw/cl829_mtr_dev_input_20261212/all_01
cd $D
E="env -i HOME=$D PATH=/usr/bin:/bin LANG=C.UTF-8 PYTHONIOENCODING=utf-8 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1"
date -Is
{ hostname; uname -r; grep PRETTY_NAME /etc/os-release; lscpu | grep "Model name\\|^CPU(s)"; $E $P -B -s -c "import sys,numpy,torch,h5py;print('python',sys.version.split()[0],'numpy',numpy.__version__,'torch',torch.__version__,'h5py',h5py.__version__)"; sha256sum package/label_free_entry/real_window/mtr_source_readback/run_raw_window.py; } > ENV.txt 2>&1
cat ENV.txt
$E $P -s -B package/tools/build_inputs_split_r2.py --facts package/tools/FACTS_dev.json --facts-sha256 37cfe3cd29d4793f961fc3b9b9859422988754aedef25ff541346f9695f61f4e --registration package/tools/REGISTRATION_dev_r2.json --registration-sha256 %(rsha)s --select all --out dev_all --workers 6 > dev_all_stdout.txt 2> dev_all_stderr.txt
rc=$?; echo "BUILD_RC $rc"; date -Is
tail -c 900 dev_all_stderr.txt
if [ $rc -eq 0 ]; then
  cp dev_all_stdout.txt dev_all/stdout.txt
  $E $P -s -B code/check_split_build.py dev_all $O/WINDOWS.jsonl /home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json --selftest > check_split.log 2>&1 & a=$!
  $E $P -s -B code/check_rebuild.py dev_all $O code/ledger_06.py code/ledger_07.py work 7 > check_rebuild.log 2>&1 & b=$!
  wait $a; echo "SPLIT_RC $?"; wait $b; echo "REBUILD_RC $?"
  echo "--- check_split"; cat check_split.log; echo "--- check_rebuild"; cat check_rebuild.log
  sha256sum dev_all/WINDOWS.jsonl dev_all/RECEIPT.json
fi
date -Is
echo REBUILD_END
EOF_R
setsid nohup taskset -c 0-7 nice -n 19 ionice -c 2 -n 7 bash run_rebuild.sh > rebuild.log 2>&1 < /dev/null &
echo "PID $!"
sleep 30
cat rebuild.log; wc -l dev_all/WINDOWS.jsonl; uptime
echo D11_END
''' % dict(hexed=hexed, psha=sha(pack), sums=sums, rsha=sha(R))
with open(T5 / 'cl1332_mtr_nuplan_118/exec/site241/remote/d11_rebuild_r2.sh', 'x', encoding='utf-8', newline='\n') as f: f.write(s)
print(sums, len(pack), len(s), 'registration', sha(R))
