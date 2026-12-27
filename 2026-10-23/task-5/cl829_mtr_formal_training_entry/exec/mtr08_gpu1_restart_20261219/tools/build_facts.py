"""Write the two facts files of seed 08 attempt a0002: CHAIN_FACTS.json for the start chain and FACTS_S08_A0002.json for the unchanged auto-resume program.
The resume facts are seed 07's own (0f29a449...) with the fields that name the seed, the attempt and its places replaced; every replaced field is printed.
usage: python -B tools/build_facts.py"""
import hashlib
import json
import sys
from pathlib import Path

N = Path(__file__).resolve().parents[1]
C, P = N / 'package/control', N / 'package/prog'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
F07 = N.parent / 'mtr0708_autoresume_20261212/facts/FACTS_S07.json'
if sha(F07) != '0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4':
    sys.exit('REFUSED: FACTS_S07.json differs')
seven = json.loads(F07.read_bytes())
R, ID = '/tmp3/thsxw_mtr_formal', 'cl829-mtr-nuplan-s20261008'
CTRL, HOME, NEW = R + '/control/' + ID + '-gpu1', R + '/mtr08_gpu1_20261219', ID + '-a0002'
doc = json.loads((C / 'MTR_NUPLAN_S20261008_A0002.json').read_bytes())
at = lambda n: CTRL + '/' + n


def write(name, value):
    with open(P / 'facts' / name, 'xb') as h:
        h.write((json.dumps(value, indent=1, sort_keys=True) + '\n').encode())
    print(sha(P / 'facts' / name), name)


resume = dict(seven, config=at('MTR_NUPLAN_S20261008_A0002.json'), config_sha256=sha(C / 'MTR_NUPLAN_S20261008_A0002.json'), control=CTRL, first_attempt=2, identity=ID,
              launcher=at('launch_08_a0002.py'), launcher_sha256=sha(C / 'launch_08_a0002.py'), nas=doc['mtr']['replica']['path'], seed=20261008, ss='08', state=HOME + '/state_resume')
for k in sorted(seven):
    if resume[k] != seven[k]:
        print('RESUME_FACT %s\n   07    %s\n   08a2  %s' % (k, seven[k], resume[k]))
print('RESUME_FACT_SAME ' + ' '.join(k for k in sorted(seven) if resume[k] == seven[k]))
write('FACTS_S08_A0002.json', resume)
names = ('MTR_NUPLAN_S20261008_A0002.json', 'application_s08_a0002.json', 'registration_s08_a0002.json', 'launch_08_a0002.py', 'NEW_ATTEMPT_RECORD_s08_a0002.json')
write('CHAIN_FACTS.json', {
    'attempt': NEW, 'state': HOME + '/state_chain', 'release': at('RELEASE_S08_A0002.json'), 'config': at(names[0]), 'launcher': at(names[3]), 'installed': {at(n): sha(C / n) for n in names},
    'output': doc['fields']['output_dir']['value'], 'job': at('runner-' + NEW), 'gpu_uuid': doc['fields']['required_process_env']['value']['CUDA_VISIBLE_DEVICES'],
    'proc': '/proc', 'nvidia_smi': ['nvidia-smi'], 'drive_test': ['timeout', '-k', '5s', '20s', 'test', '-w', resume['nas']], 'nas_mount': seven['nas_mount'],
    'launch': ['/usr/bin/python3', '-I', '-S', '-B', at(names[3]), 'submit'], 'poll': 15.0, 'heartbeat': 1800.0, 'first_step': 7200.0,
    'previous': {'identity': seven['identity'], 'epochs': 40, 'records': R + '/runs/' + seven['identity'] + '-a*/runs/*/run_end_record.json', 'control': seven['control'], 'nas': seven['nas']}})
