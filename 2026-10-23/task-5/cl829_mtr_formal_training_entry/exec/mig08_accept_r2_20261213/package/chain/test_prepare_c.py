"""Runs the REAL prepare_c of an acceptance program and judges its resume configuration with the entry's own code (CPU, starts nothing).
The first acceptance failed there: its rehearsal skipped prepare_c.
usage: python -B test_prepare_c.py ACCEPT.py ENTRY_DIR REF_A_S2_BOUND.json NEW_WORK_DIR [--real]
 without --real: a stand-in checkpoint and lineage are made in NEW_WORK_DIR; resolve + flow + binding digest are checked
 with --real (server): the finished ref_a run named in the configuration is read, plus mtr options, bound roots, origin row and recovery state
Only these fields of the copied ref_a configuration are pointed at NEW_WORK_DIR: write_domain (and, for the stand-in, output_dir and the
registration path, whose effect on the digest is the same for both sides).  Nothing outside NEW_WORK_DIR is written."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

accept, entry, cfg, work = [Path(x).resolve() for x in sys.argv[1:5]]
real = '--real' in sys.argv
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
sys.path.insert(0, str(entry))
import entry_checkpoint
import entry_config

spec = importlib.util.spec_from_file_location('accept_under_test', str(accept))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
work.mkdir(parents=True, exist_ok=False)
for d in ('ref_a/runs', 'ref_a/control', 'state'):
    (work / d).mkdir(parents=True)
doc = json.loads(cfg.read_bytes())
f = doc['fields']
f['write_domain']['value'] = str(work / 'ref_a')


def binding(d, mode):
    v = entry_config.resolve({k: x for k, x in d.items() if k != 'mtr'}, mode)
    entry_config.check_flow(v, mode, mode)
    v['mtr'] = d['mtr']
    return v, entry_checkpoint.binding_config_sha256(v)


if not real:
    reg = (cfg.parent / 'registration.json').read_bytes()
    (work / 'ref_a/registration.json').write_bytes(reg)
    doc['mtr']['registration'] = {'path': str(work / 'ref_a/registration.json'), 'sha256': hashlib.sha256(reg).hexdigest()}
    out = work / 'ref_a/runs' / f['run_identity']['value']
    (out / 'checkpoints').mkdir(parents=True)
    f['output_dir']['value'] = str(out)
    ck = out / 'checkpoints/epoch=001-bstandin.ckpt'
    ck.write_bytes(b'stand-in checkpoint\n')
    rows = [{'kind': 'run_start', 'run_id': 'standin', 'root_id': f['run_identity']['value'], 'binding_config_sha256': binding(doc, 'segment')[1]},
            {'kind': 'checkpoint_complete', 'epoch': 1, 'global_step': 2, 'checkpoint_path': str(ck), 'checkpoint_sha256': sha(ck), 'run_id': 'standin', 'root_id': f['run_identity']['value']}]
    (out / 'RUN_LINEAGE.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
(work / 'ref_a/s2_bound.json').write_text(json.dumps(doc, sort_keys=True, indent=2) + '\n')
M.ROOT = work
argv = M.Run(work / 'state', 'real', None).prepare_c()
opt = dict(zip(argv[3::2], argv[4::2]))
made = json.loads(Path(opt['--config']).read_bytes())
start, = [r for r in map(json.loads, (Path(f['output_dir']['value']) / 'RUN_LINEAGE.jsonl').read_text().splitlines()) if r['kind'] == 'run_start']
problems = []
if opt['--mode'] != 'resume' or sha(opt['--config']) != opt['--config-sha256'] or sha(opt['--resume-checkpoint']) != opt['--resume-sha256'] or opt['--resume-run-id'] != start['run_id']:
    problems.append('resume arguments do not name the epoch-1 checkpoint of the run')
values, digest = binding(made, 'resume')
if real:
    import lineage_check
    import mtr_runtime
    import torch
    values['mtr'] = mtr_runtime.check_options(values, made['mtr'], 'resume', {})
    digest = entry_checkpoint.binding_config_sha256(values)
    view = lineage_check.load_bound_roots(values['parent_roots'])
    row = entry_checkpoint.resolve_resume(view, opt['--resume-root-id'], opt['--resume-checkpoint'], opt['--resume-sha256'], opt['--resume-run-id'])
    expected = {'binding_config_sha256': digest, 'manifest_sha256': start['manifest_sha256'], 'seed': values['seed'],
                'source_sha256': hashlib.sha256(json.dumps(values['bound_source_sha256'], sort_keys=True).encode()).hexdigest()}
    problems += entry_checkpoint.qualify_row(view, row, expected, entry_checkpoint.recovery_state_problems(lambda p: torch.load(p, map_location='cpu', weights_only=False)))
elif digest != start['binding_config_sha256']:
    problems.append('binding_config_sha256 differs from this run')
if Path(values['output_dir']).exists():
    problems.append('output folder exists')
print(json.dumps({'mode': 'real' if real else 'standin', 'accept_sha256': sha(accept), 'binding_ref_a': start['binding_config_sha256'], 'binding_ref_c': digest,
                  'replica_path_ref_c': made['mtr']['replica']['path'], 'problems': problems}, sort_keys=True))
print('PREPARE_C', 'PASS' if not problems else 'REFUSED')
sys.exit(0 if not problems else 4)
