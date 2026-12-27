"""Copy the bound inputs into package_r1 with the folder layout the accepted entry expects; write FACTS, the build registration, the
digest list and the deploy script.  Sends nothing.  usage: python -B make_package.py"""
import base64
import datetime
import hashlib
import io
import json
import shutil
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
T5 = next(p for p in HERE.parents if p.name == 'task-5')
PKG = HERE / 'package_r1'
LFE = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry'
C131 = T5 / 'cl131_post_seed2_tools/tools/cl131'
REMOTE = '/home/thsxw/cl829_mtr_dev_input_20261212'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
KNOWN = {'label_free_entry/real_window/mtr_source_readback/run_raw_window.py': 'b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b',
         'label_free_entry/work/entry.py': '3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe',
         'label_free_entry/work/editor.py': '048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259',
         'cl131_post_seed2_tools/tools/cl131/native_rows.py': 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa',
         'cl131_post_seed2_tools/tools/cl131/common.py': '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'}
PKG.mkdir()
pairs = [(HERE / 'tools/build_dev_inputs.py', 'tools/build_dev_inputs.py')]
pairs += [(p, 'cl131_post_seed2_tools/tools/cl131/' + p.name) for p in sorted(C131.glob('*.py'))]
pairs += [(LFE / 'work' / n, 'label_free_entry/work/' + n) for n in ('entry.py', 'editor.py', 'mtr_adapter.py')]
back = LFE / 'real_window/mtr_source_readback'
pairs += [(back / n, 'label_free_entry/real_window/mtr_source_readback/' + n) for n in ('run_raw_window.py', 'CONFIG_BINDING.json')]
pairs += [(p, 'label_free_entry/real_window/mtr_source_readback/' + p.relative_to(back).as_posix()) for p in sorted((back / 'bound_source').rglob('*')) if p.is_file() and '__pycache__' not in p.parts]
route = LFE / 'real_window/raw_history_route'
names = json.loads((route / 'PACKET_MANIFEST.json').read_text(encoding='utf-8'))['files']
pairs += [(route / n, 'label_free_entry/real_window/raw_history_route/' + n) for n in sorted(set(names) | {'HANDOFF.md', 'CLAIMS_HANDOFF_3.txt', 'PACKET_MANIFEST.json'})]
digests = {}
for src, rel in pairs:
    (PKG / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, PKG / rel)
    digests[rel] = sha(PKG / rel)
for rel, want in KNOWN.items():
    assert digests[rel] == want, rel
facts = dict(schema='cl829-mtr-dev-input-facts-v1', threads=1, package_sha256=digests,
             scene_root='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1',
             scene_manifest='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json',
             scene_manifest_sha256='31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75',
             cache_dir='/home/thsxw/cl788/full01_20261130_s05/full/cache',
             cache_index_sha256='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
(PKG / 'FACTS.json').write_bytes((json.dumps(facts, indent=1, sort_keys=True) + '\n').encode())
reg = dict(event='MTR nuPlan development input build, not a read', host=241, labels='none', selections=['a1', 'fixed32', 'all'], facts_sha256=sha(PKG / 'FACTS.json'),
           recorded=datetime.datetime.now().astimezone().isoformat(timespec='seconds'), dispatch='SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md',
           dispatch_sha256='fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608',
           scope='2,915 development scenes are opened on 241; frames after the anchor are zeroed in memory and never written; no label, score or judgement is read',
           record_place='kept in the executor records; the line for the development access log is handed to the coordinator and not written by this session')
(PKG / 'BUILD_REGISTRATION.json').write_bytes((json.dumps(reg, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode())
files = sorted(p for p in PKG.rglob('*') if p.is_file())
sums = ''.join('%s  %s\n' % (sha(p), p.relative_to(PKG).as_posix()) for p in files)
(PKG / 'SUMS.txt').write_bytes(sums.encode())
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:xz') as tar:
    for p in files + [PKG / 'SUMS.txt']:
        info = tarfile.TarInfo(p.relative_to(PKG).as_posix())
        info.size, info.mode, info.mtime = p.stat().st_size, 0o400, 0
        tar.addfile(info, io.BytesIO(p.read_bytes()))
blob = buf.getvalue()
text = base64.encodebytes(blob).decode()
(HERE / 'remote/deploy_r1.sh').write_bytes(('''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
df -B1 --output=avail /home/thsxw | tail -1
D=%s
test ! -e $D
mkdir -p $D/package_r1
cd $D/package_r1
base64 -d > ../package_r1.tar.xz <<'B64'
%sB64
echo "%s  ../package_r1.tar.xz" | sha256sum -c
tar -xJf ../package_r1.tar.xz
echo "%s  SUMS.txt" | sha256sum -c
sha256sum -c --quiet SUMS.txt && echo SUMS_OK $(wc -l < SUMS.txt)
echo DEPLOYED
''' % (REMOTE, text, hashlib.sha256(blob).hexdigest(), sha(PKG / 'SUMS.txt'))).encode())
print('files', len(files), 'archive', len(blob), 'FACTS', sha(PKG / 'FACTS.json'), 'REG', sha(PKG / 'BUILD_REGISTRATION.json'))
