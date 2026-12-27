"""make_arm.py against small stand-in release documents: one complete (must pass), four with one thing missing each (must be refused).  usage: python -B test_make_arm.py WORK_DIR"""
import hashlib
import subprocess
import sys
from pathlib import Path

N, W = Path(__file__).resolve().parents[1], Path(sys.argv[1])
W.mkdir(parents=True, exist_ok=False)
sha = lambda b: hashlib.sha256(b).hexdigest()
names = ['package/control/MTR_NUPLAN_S20261008_A0002.json', 'package/control/launch_08_a0002.py', 'package/prog/chain_mtr08_gpu1.py', 'package/prog/facts/CHAIN_FACTS.json',
         '../mtr0708_autoresume_20261212/tools/auto_resume_142.py', 'package/prog/facts/FACTS_S08_A0002.json']
d = [sha((N / n).read_bytes()) for n in names]
good = []


def case(name, digests, result='PASS', attempt='cl829-mtr-nuplan-s20261008-a0002', wrong=False):
    doc, rec = W / (name + '.md'), W / (name + '.txt')
    doc.write_bytes(('TEST DOCUMENT, NOT A RELEASE\n' + attempt + '\n' + '\n'.join(digests) + '\n').encode())
    h = sha(doc.read_bytes())
    rec.write_text('sha256 %s\nRESULT: %s\n' % (h, result), encoding='utf-8')
    r = subprocess.run([sys.executable, '-B', str(N / 'tools/make_arm.py'), str(doc), 'f' * 64 if wrong else h, str(rec), str(W / ('out_' + name))], stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    ok = r.returncode == 0 and (W / ('out_' + name) / 'arm_01.sh').is_file() if name == 'complete' else r.returncode != 0 and 'REFUSED' in r.stderr and not (W / ('out_' + name)).exists()
    good.append(ok)
    print('PASS' if ok else 'FAIL', name, 'rc', r.returncode, (r.stderr.strip() or r.stdout.strip().splitlines()[-1])[:200])


case('complete', d)
case('one_digest_missing', d[:-1])
case('receipt_refused', d, result='REFUSED')
case('wrong_digest', d, wrong=True)
case('old_attempt_named', d, attempt='cl829-mtr-nuplan-s20261008-a0001')
print('TEST_MAKE_ARM %s %d/%d' % ('PASS' if all(good) else 'FAIL', sum(good), len(good)))
sys.exit(0 if all(good) else 1)
