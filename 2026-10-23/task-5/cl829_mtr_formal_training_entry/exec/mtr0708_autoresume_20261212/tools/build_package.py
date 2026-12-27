"""Facts of both seeds, and one deploy script that carries the package to 142 (base64 tar, every file checked by digest).
usage: python -B build_package.py PACKAGE_NAME        writes facts/FACTS_S07.json, facts/FACTS_S08.json, remote/deploy_<PACKAGE_NAME>.sh
The deploy script writes only under /tmp3/thsxw_mtr_formal/mtr0708_resume/<PACKAGE_NAME>; it starts nothing."""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CH = HERE.parent / 'mtr0708_chains_20261212'
NAME = sys.argv[1]
R = '/tmp3/thsxw_mtr_formal'
PKG = R + '/mtr0708_resume/' + NAME


def sha(b):
    return hashlib.sha256(b).hexdigest()


SEEDS = {'07': ('GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe', '395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4', '28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a'),
         '08': ('GPU-d675772b-2b14-5155-8855-14786b425f58', '775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc', '89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded')}
entry = json.loads((HERE / 'facts/ENTRY_RESUME_SHA256.json').read_bytes())
files = {}
for p in sorted((HERE / 'entry_resume').glob('*.py')):
    files['entry_resume/' + p.name] = p.read_bytes()
    assert sha(files['entry_resume/' + p.name]) == entry[p.name]
for n in ('auto_resume_142.py', 'derive_resume.py', 'standin_entry.py', 'rehearse_resume.py'):
    files['tools/' + n] = (HERE / 'tools' / n).read_bytes()
for ss, (uuid, config_sha, launcher_sha) in SEEDS.items():
    text = (CH / ('launchers/launch_%s_a0001.py' % ss)).read_bytes()
    assert sha(text) == launcher_sha
    files['launchers/launch_%s_a0001.py' % ss] = text
    ident = 'cl829-mtr-nuplan-s202610' + ss
    ctrl = R + '/control/' + ident
    facts = {'seed': int('202610' + ss), 'ss': ss, 'identity': ident, 'first_attempt': 1, 'target_epochs': 40, 'max_resumes': 3, 'gpu_uuid': uuid,
             'control': ctrl, 'runs': R + '/runs', 'state': R + '/mtr0708_resume/state_' + ss, 'nas': '/home/thsxw/labdrive_home/mtr_formal/nuplan/202610' + ss,
             'nas_mount': {'path': '/home/thsxw/labdrive_home', 'fstype': 'fuse.sshfs', 'source': 'thsxw@140.112.28.100:/home'},
             'config': ctrl + '/MTR_NUPLAN_S202610%s_CANDIDATE.json' % ss, 'config_sha256': config_sha, 'launcher': ctrl + '/launch_%s_a0001.py' % ss, 'launcher_sha256': launcher_sha,
             'derive': PKG + '/tools/derive_resume.py', 'derive_sha256': sha(files['tools/derive_resume.py']), 'entry_resume': PKG + '/entry_resume', 'entry_resume_sha256': entry,
             'launch_entry': PKG + '/entry_resume/entry_launcher.py', 'python': '/home/thsxw/cl464/venv310/bin/python',
             'poll': 60.0, 'heartbeat': 1800.0, 'exit_wait': 1800.0, 'first_step_wait': 7200.0}
    raw = (json.dumps(facts, indent=1, sort_keys=True) + '\n').encode()
    (HERE / ('facts/FACTS_S%s.json' % ss)).write_bytes(raw)
    files['facts/FACTS_S%s.json' % ss] = raw
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for n, b in files.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
sums = ''.join('%s  %s\n' % (sha(b), n) for n, b in sorted(files.items()))
(HERE / ('records/SUMS_%s.txt' % NAME)).write_bytes(sums.encode())
script = '''nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
set -euo pipefail
umask 077
P=%s
test ! -e "$P"
mkdir -p "$P"
base64 -d <<'B64' | tar -xz -C "$P"
%s
B64
cd "$P"
sha256sum -c --quiet <<'SUMS'
%sSUMS
echo "SUMS_OK %d"
date -Is
''' % (PKG, '\n'.join(base64.b64encode(buf.getvalue()).decode()[i:i + 120] for i in range(0, len(base64.b64encode(buf.getvalue())), 120)), sums, len(files))
(HERE / ('remote/deploy_%s.sh' % NAME)).write_bytes(script.encode())
for n in ('07', '08'):
    print('FACTS_S%s' % n, sha(files['facts/FACTS_S%s.json' % n]))
print('program', sha(files['tools/auto_resume_142.py']), 'files', len(files), 'deploy', sha(script.encode()))
