"""Write remote/place_rehearsal_142.sh: put the CL1103 rehearsal into ONE new folder on 142 and check its bytes; runs nothing there.
Owner's word: OWNER_WORDS_REHEARSAL_ON_142_20261213.md (CPU only, one new folder).  usage: python -B build_rehearsal_142.py OUT.sh"""
import base64
import gzip
import hashlib
import io
import sys
import tarfile
from pathlib import Path

RS = Path(__file__).resolve().parents[1]
EXEC = RS.parents[2]
sha = lambda b: hashlib.sha256(b).hexdigest()
M = 'mig08_accept_r2_20261213/'
names = [M + 'pause08/' + n for n in ('controlled_stop.json', 'OWNER_APPROVAL_STOP_AFTER_EPOCH1_20261213.md', 'RECORD_STOP_REQUEST_PLACED_20261213.md', 'RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md')]
names += [M + 'pause08/resume/tools/' + n for n in ('resume_after_stop_142.py', 'check_resume_config_r2.py', 'rehearse_after_stop_r2.py', 'test_stop_resume_cpu_r4.py')]
names += [M + 'pause08/resume/facts/FACTS_S08_R3.json', M + 'package/acceptance/tools/compare_acceptance.py', 'mtr0708_chains_20261212/launchers/launch_08_a0001.py']
names += ['nuplan_mig08_acceptance_20261206/configs/r2/' + n for n in ('MTR_NUPLAN_S20261008_CANDIDATE.json', 'registration_s08.json', 'application_s08_a0001.json')]
names += ['mtr0708_autoresume_20261212/tools/' + n for n in ('auto_resume_142.py', 'derive_resume.py', 'standin_entry.py')]
for d in ('entry_resume', 'entry_bound_142'):
    names += sorted(p.relative_to(EXEC).as_posix() for p in (EXEC / 'mtr0708_autoresume_20261212' / d).glob('*.py'))
raw = {n: (EXEC / n).read_bytes() for n in names}
raw['SUMS.sha256'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in raw.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for n, b in raw.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
blob = base64.encodebytes(gzip.compress(buf.getvalue(), mtime=0)).decode().strip()
text = '''nvidia-smi --query-gpu=index,memory.used --format=csv
# CL1103 rehearsal, owner's word of 2026-12-13 20:15:01: one new folder on 142, CPU only.  This script only places the files.
set -euo pipefail
umask 077
W=/tmp3/thsxw_cl1103_rehearsal_20261213
date -Is
test ! -e $W
mkdir $W
mkdir $W/exec
base64 -d <<'B64' | tar -xz -C $W/exec
%s
B64
echo "%s  $W/exec/SUMS.sha256" | sha256sum -c
(cd $W/exec && sha256sum -c --quiet SUMS.sha256 && echo REHEARSAL_FILES_OK)
du -sh $W
date -Is
echo PLACED_REHEARSAL
''' % (blob, sha(raw['SUMS.sha256']))
Path(sys.argv[1]).write_bytes(text.encode())
print(sha(text.encode()), sys.argv[1], len(raw), 'files')
