"""Facts of both splits, the development registration, and the 241 script that rehearses the split builder on the whole development split.
usage: python -B make_split_package.py      refuses to overwrite; the held-out registration is a template without a release"""
import datetime
import hashlib
import json
from pathlib import Path

H = Path(__file__).resolve().parent.parent
DEV = H.parent / 'mtr_dev_input_20261212'
sha = lambda b: hashlib.sha256(b).hexdigest()
old = json.loads((DEV / 'package_r1/FACTS.json').read_text(encoding='utf-8'))
base = dict(schema='cl829-mtr-split-input-facts-v1', threads=1, package_sha256=old['package_sha256'])
facts = {
    'dev': dict(base, split='dev', windows_total=2915, scene_root=old['scene_root'], scene_manifest=old['scene_manifest'], scene_manifest_sha256=old['scene_manifest_sha256'],
                reference_cache='/home/thsxw/cl131/formal_s20261007/cache_v2', reference_windows_sha256='0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57'),
    'heldout': dict(base, split='heldout', windows_total=4817, scene_root='/home/thsxw/cl999_heldout_build/scenes', scene_manifest='/home/thsxw/cl999_heldout_build/inputs/plan/manifest.json',
                    scene_manifest_sha256='f0e4b74dc1b6413456e050477a3d4462c5fa4ee5739e1c14b5b1ebe1ef35d0c8', reference_cache='/home/thsxw/cl999_ho7b_decision/cache',
                    reference_windows_sha256='908f3340ca55cbdef27df7dc4adb7659daffffa0a7667bcb768604c2f378ad88')}


def put(p, b):
    if p.exists():
        raise SystemExit('exists: %s' % p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    print(sha(b), p.relative_to(H).as_posix())
    return sha(b)


dump = lambda x: (json.dumps(x, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')
fs = {k: put(H / ('pkg/FACTS_%s.json' % k), dump(v)) for k, v in facts.items()}
now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
reg = put(H / 'pkg/REGISTRATION_dev.json', dump(dict(event='MTR nuPlan development input build, not a read', split='dev', host=241, labels='none', selections=['fixed32', 'all'], facts_sha256=fs['dev'],
          recorded=now, dispatch='SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md section 2', dispatch_sha256='fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608',
          scope='rehearsal of the held-out builder on the 2,915 development scenes; frames after the anchor are zeroed in memory and never written; no label is read')))
put(H / 'pkg/REGISTRATION_heldout_TEMPLATE.json', dump(dict(event='MTR nuPlan held-out input build, not a read', split='heldout', host=241, labels='none', selections=['all'], facts_sha256=fs['heldout'],
    recorded=None, release=None, release_sha256=None, note='the release is the 7b document that names the scene manifest digest and the facts digest; without it the program refuses before opening anything')))
prog = (H / 'tools/build_inputs_split.py').read_bytes()
names = [('tools/build_inputs_split.py', prog)] + [('tools/' + n, (H / 'pkg' / n).read_bytes()) for n in ('FACTS_dev.json', 'REGISTRATION_dev.json')]
L = ['nvidia-smi --query-gpu=index,memory.used --format=csv,noheader', 'set -eu', 'umask 077', 'D=/home/thsxw/cl829_mtr_input_split_r1', 'SRC=/home/thsxw/cl829_mtr_dev_input_20261212/package_r1',
     'A=$(df -B1 --output=avail /home/thsxw | tail -1); echo avail $A', '[ "$A" -gt 60000000000 ]', 'date -Is', 'test ! -e $D', 'mkdir $D', 'cp -r $SRC $D/package', 'chmod -R u+w $D/package', 'cd $D/package']
for i, (n, b) in enumerate(names):
    body = b.decode('utf-8')
    assert 'EOF_%d' % i not in body and body.endswith('\n')
    L += ["cat > %s <<'EOF_%d'" % (n, i), body[:-1], 'EOF_%d' % i, "echo '%s  %s' | sha256sum -c" % (sha(b), n)]
L += ['cd $D', 'P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10',
      'E="env -i HOME=$D PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1"',
      'setsid $E nice -n 19 $P -s -B package/tools/build_inputs_split.py --facts package/tools/FACTS_dev.json --facts-sha256 %s --registration package/tools/REGISTRATION_dev.json --registration-sha256 %s --select all --out dev_all --workers 6 > dev_all_stdout.txt 2> dev_all_stderr.txt < /dev/null &' % (fs['dev'], reg),
      'sleep 25', 'cat dev_all_stdout.txt; tail -c 800 dev_all_stderr.txt; wc -l dev_all/WINDOWS.jsonl; uptime', 'echo STARTED']
put(H / 'remote/run_split_dev_241.sh', ('\n'.join(L) + '\n').encode('utf-8'))
