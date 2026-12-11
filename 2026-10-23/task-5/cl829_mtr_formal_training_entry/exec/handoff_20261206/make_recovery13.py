"""Adapt the used a0012 recovery (prepare/driver/status/stage) to the sixth CUDA timeout: new attempt a0013 resumes the
published epoch E of a0012. The failure facts come from the facts file written by facts13_from_probe.py from the
failure probe. Reads recovery12 as a template only; recovery12 files are not re-executed.

Same mapping as make_recovery12.py, one attempt later; the stage script is the a0012 stage with the attempt numbers
moved by one and the files line rebuilt (make_recovery12.py wrote the same text from a literal).
usage: python -B make_recovery13.py FACTS13.json [DEST]   (DEST defaults to recovery13; another DEST only for dry tests)
"""
import base64, difflib, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R12 = HERE / 'recovery12'
FACTS = Path(sys.argv[1])
DEST = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / 'recovery13'
facts = json.loads(FACTS.read_bytes())
DEST.mkdir(exist_ok=False)


def put(name, text):
    (DEST / name).write_bytes(text.replace('\r\n', '\n').encode())


def adapt(text, mapping):
    # Simultaneous replacement avoids changing an old identity twice.
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def checked(name, text, mapping):
    missing = [k for k in mapping if k not in text]
    assert not missing, (name, missing)
    return adapt(text, mapping)


E, S = facts['completed_epochs'], facts['global_step']
assert facts['attempt'] == 12 and facts['root_id'] == 'cl829-mtr-womd-s20261006-a0012', facts
assert isinstance(E, int) and 27 < E < 40 and isinstance(S, int) and S > 51327, (E, S)
assert re.fullmatch('[0-9a-f]{32}', facts['run_id']) and re.fullmatch('[0-9a-f]{64}', facts['checkpoint_sha256'])
config12 = R12 / 'observed/6181/MTR_WOMD_S20261006_NAS.json'
receipt12 = R12 / 'observed/6181/TARGET_NAS_PARSE_RECEIPT.json'
assert sha(config12) == 'f7816bcbbe742307d15bd969a669421fb1e06e10b72c006ec683e4fb3b685fa1'
assert sha(receipt12) == '2ad0883c904224a8b2a7bf662fa716588646c9d4c8d862ae5118628bb436a83d'
mapping = {
    'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12',
    'evo_nas_cuda_recovery12': 'evo_nas_cuda_recovery13',
    'a0011': 'a0012', 'a0012': 'a0013', 'fr11': 'fr12',
    'e7a7f671bf9b4a70a15c2f283cc6506e': facts['run_id'],
    '5e2ec06b4e5c0e56fff2d11e35c382e3b701c32ca3cae50e7dca64eb8d5a744e': sha(config12),
    '131daa51c9308575b355baae876acf2f37bbe1f84296b07970b47b81d6aaaa31': sha(receipt12),
    'dedbdddfc38c425fec9d9da6fa1e2af6ac82a2dc58077a027778f7a72a2dc224': facts['checkpoint_sha256'],
    '==27': '==%d' % E, "'epoch':27": "'epoch':%d" % E, "'completed_epoch':27": "'completed_epoch':%d" % E,
    '51327': str(S), 'epoch=028': 'epoch=%03d' % (E + 1),
    'Fifth CUDA launch-timeout interruption': 'Sixth CUDA launch-timeout interruption',
    'epoch27, repeat incomplete epoch28': 'epoch%d, repeat incomplete epoch%d' % (E, E + 1)}
old = (R12 / 'prepare_resume12.py').read_text(encoding='utf-8')
new = checked('prepare', old, mapping)
put('prepare_resume13.py', new)
driver = (R12 / 'run_three_seeds_nas.py').read_text(encoding='utf-8')
put('run_three_seeds_nas.py', checked('driver', driver, {'evo_nas_cuda_recovery12': 'evo_nas_cuda_recovery13', 'fr12': 'fr13'}))
put('read_current.sh', checked('read_current', (R12 / 'read_current.sh').read_text(encoding='utf-8'), {'fr12': 'fr13', 'a0012': 'a0013'}))
put('PREPARE_DIFF.txt', ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                                     fromfile='prepare_resume12.py', tofile='prepare_resume13.py')))
put('DRIVER_DIFF.txt', ''.join(difflib.unified_diff(driver.splitlines(True), (DEST / 'run_three_seeds_nas.py').read_text(encoding='utf-8').splitlines(True),
                                                    fromfile='recovery12/run_three_seeds_nas.py', tofile='recovery13/run_three_seeds_nas.py')))
files = {}
for name in ('prepare_resume13.py', 'run_three_seeds_nas.py'):
    raw = (DEST / name).read_bytes()
    compile(raw, name, 'exec')
    files[name] = {'sha256': hashlib.sha256(raw).hexdigest(), 'base64': base64.b64encode(raw).decode()}
stage_map = {'nas_cuda_recovery11': 'nas_cuda_recovery12', 'nas_cuda_recovery12': 'nas_cuda_recovery13',
             'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12', 'evo_nas_cuda_recovery12': 'evo_nas_cuda_recovery13',
             'fr11': 'fr12', 'prepare_resume12.py': 'prepare_resume13.py', 'CL829_PREP12': 'CL829_PREP13'}
stage_lines = (R12 / 'stage_and_prepare12.sh').read_text(encoding='utf-8').split('\n')
at = [i for i, line in enumerate(stage_lines) if line.startswith('files=')]
assert len(at) == 1, at
stage = '\n'.join('files=' + repr(files) if i == at[0] else adapt(line, stage_map) for i, line in enumerate(stage_lines))
put('stage_and_prepare13.sh', stage)
put('FACTS13_USED.json', json.dumps(facts, indent=2, sort_keys=True) + '\n')
for p in sorted(DEST.iterdir()):
    if p.is_file():
        print(p.name, sha(p))
