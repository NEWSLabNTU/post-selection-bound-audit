"""supersedes build_stage_a.py: the ruling CL1104 among the evidence, facts R3, config check r2.
Write remote/stage_a_142.sh: place the resume package of seed 08 beside the armed one and test it on 142, CPU only.  Sends nothing.
To be run on 142 ONLY after the coordinator's release; starts no training.  usage: python -B build_stage_a_r2.py OUT.sh"""
import base64
import gzip
import hashlib
import io
import sys
import tarfile
from pathlib import Path

RS = Path(__file__).resolve().parents[1]
F, AR = RS.parents[1], RS.parents[2] / 'mtr0708_autoresume_20261212'
sha = lambda b: hashlib.sha256(b).hexdigest()
FILES = {'tools/resume_after_stop_142.py': RS / 'tools/resume_after_stop_142.py', 'tools/check_resume_config_r2.py': RS / 'tools/check_resume_config_r2.py',
         'tools/test_stop_resume_cpu_r4.py': RS / 'tools/test_stop_resume_cpu_r4.py', 'tools/compare_acceptance.py': F / 'package/acceptance/tools/compare_acceptance.py',
         'facts/FACTS_S08_R3.json': RS / 'facts/FACTS_S08_R3.json'}
FILES.update({'evidence/' + n: RS.parent / n for n in ('OWNER_APPROVAL_STOP_AFTER_EPOCH1_20261213.md', 'RECORD_STOP_REQUEST_PLACED_20261213.md', 'RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md')})
raw = {n: p.read_bytes() for n, p in sorted(FILES.items())}
raw['SUMS.sha256'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in raw.items()).encode()
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for n, b in raw.items():
        i = tarfile.TarInfo(n)
        i.size, i.mode = len(b), 0o600
        t.addfile(i, io.BytesIO(b))
blob = base64.encodebytes(gzip.compress(buf.getvalue(), mtime=0)).decode()
text = '''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1103 step A: place the resume package of seed 08 and test it.  CPU only; starts no training; sends no signal; changes one name: the used stop request.
set -euo pipefail
umask 077
R=/tmp3/thsxw_mtr_formal
K=$R/control/cl829-mtr-nuplan-s20261008
P=$R/mtr0708_resume/package_r2_after_stop
A1=$R/mtr0708_resume/package_r1
J=$K/runner-cl829-mtr-nuplan-s20261008-a0001
date -Is
echo "== the first attempt has ended by the request"
cat $J/terminal.json; echo
grep -q '"rc": 12' $J/terminal.json
test ! -e $K/runner-cl829-mtr-nuplan-s20261008-a0002
test ! -e $R/runs/cl829-mtr-nuplan-s20261008-a0002
echo "== package"
test ! -e $P
mkdir -p $P
base64 -d <<'B64' | tar -xz -C $P
%s
B64
echo "%s  $P/SUMS.sha256" | sha256sum -c
(cd $P && sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK)
echo "== the used request gets a new name; nothing is deleted"
echo "%s  $K/controlled_stop.json" | sha256sum -c
test ! -e $K/controlled_stop_a0001_used.json
mv -n $K/controlled_stop.json $K/controlled_stop_a0001_used.json
test ! -e $K/controlled_stop.json
echo "%s  $K/controlled_stop_a0001_used.json" | sha256sum -c
FA="--facts $P/facts/FACTS_S08_R3.json --facts-sha256 %s"
echo "== check"
/usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py $FA --check
echo "== dry run up to the launcher file"
/usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py $FA --dry $P/dry_01
C=$(ls $P/dry_01/resume_a0002/MTR_NUPLAN_S20261008_RESUME_A0002.json)
/usr/bin/python3 -I -S -B $P/tools/check_resume_config_r2.py $K/MTR_NUPLAN_S20261008_CANDIDATE.json $C
test ! -e $K/resume_a0002
test ! -e $R/runs/cl829-mtr-nuplan-s20261008-a0002
echo "== stop, then resume, against an undisturbed run: small model, CPU, this machine's own Lightning"
CUDA_VISIBLE_DEVICES= PYTHONIOENCODING=utf-8 nice -n 19 /home/thsxw/cl464/venv310/bin/python -B $P/tools/test_stop_resume_cpu_r4.py $P/cpu_01 \\
  --first-entry $R/nuplan_short_20261202_a/entry --resume-entry $A1/entry_resume --compare $P/tools/compare_acceptance.py
date -Is
echo STAGE_A_DONE
'''
request = sha((RS.parent / 'controlled_stop.json').read_bytes())
text = text % (blob.strip(), sha(raw['SUMS.sha256']), request, request, sha(raw['facts/FACTS_S08_R3.json']))
Path(sys.argv[1]).write_bytes(text.encode())
print(sha(text.encode()), sys.argv[1])
for n, b in raw.items():
    print('  ', sha(b), n)
