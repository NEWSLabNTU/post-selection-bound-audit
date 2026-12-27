"""supersedes make_facts_r2.py: one more evidence file, the ruling CL1104 on the restart basis.
Facts of the resume after the stop: those the armed program already uses for seed 08, plus what CL1103 adds.  usage: python -B make_facts_r3.py OUT.json"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
AR, PAUSE = HERE.parents[4] / 'mtr0708_autoresume_20261212', HERE.parents[2]
P1, P2 = '/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1', '/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r2_after_stop'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
f = json.loads((AR / 'facts/FACTS_S08.json').read_bytes())
f.update(state='/tmp3/thsxw_mtr_formal/mtr0708_resume/state_08_r2', base_program=P1 + '/tools/auto_resume_142.py', base_program_sha256=sha(AR / 'tools/auto_resume_142.py'),
         mig_line='MIG 7g.40gb     Device  0: (UUID: MIG-1f985427-c4d5-5325-8248-9d6294931ce8)',
         planned_stop={'attempt': 1, 'epoch': 1, 'request_sha256': sha(PAUSE / 'controlled_stop.json'), 'request_placed_at': f['control'] + '/controlled_stop.json',
                       'request_kept_at': f['control'] + '/controlled_stop_a0001_used.json',
                       'evidence': {n: {'path': P2 + '/evidence/' + x, 'sha256': sha(PAUSE / x)} for n, x in
                                    (('owner_approval', 'OWNER_APPROVAL_STOP_AFTER_EPOCH1_20261213.md'), ('placement_record', 'RECORD_STOP_REQUEST_PLACED_20261213.md'),
                                     ('restart_basis_ruling', 'RULING_CL1104_MTR08_RESTART_BASIS_LAB_CARD.md'))}})
Path(sys.argv[1]).write_bytes((json.dumps(f, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode())
print(sha(sys.argv[1]), sys.argv[1])
