"""Seed-07/08 recovery tools (r1, 2026-12-07 21:2x): fill the probe, or turn a saved probe into the facts of the next attempt.

usage:
  python -B make_s0708_facts.py probe WORK SEED FAILED_ATTEMPT_ID OUT_SH
      fills probe_s0708_template.sh into OUT_SH (exclusive create) and prints its SHA-256.
  python -B make_s0708_facts.py facts PROBE_N BASE_JSON OUT_JSON
      reads ssh_log/<PROBE_N>_10.4.42.241/stdout.txt (the CL829_S0708_PROBE line) and BASE_JSON (tag, seed, later_seeds,
      failed_attempt, new_attempt, old_package, old_config_sha256, old_receipt_sha256, old_receipt_local, old_work,
      old_control, old_driver, package, control, work), decides the case the same way prepare_template.py does, and writes
      OUT_JSON with failed_run_id, disposition and expect {case, mode, origin}. Stops (assert) on any failure outside the
      standing rule: not AcceleratorError "launch timed out" and not OutOfMemoryError "CUDA out of memory".
Reads and writes only local files.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())


def probe(work, seed, attempt, out):
    text = (HERE / 'probe_s0708_template.sh').read_text(encoding='utf-8')
    for key, value in (('__WORK__', work), ('__SEED__', str(int(seed))), ('__ATTEMPT__', attempt)):
        assert text.count(key) >= 1, key
        text = text.replace(key, value)
    with Path(out).open('xb') as handle:
        handle.write(text.encode('utf-8'))
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), out)


def facts(n, base_path, out):
    base = json.loads(Path(base_path).read_bytes())
    stdout = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.241/stdout.txt' % int(n)) if str(n).isdecimal() \
        else Path(n)   # a file path: self-test input only
    line, = [l for l in stdout.read_text(encoding='utf-8').splitlines() if l.startswith('CL829_S0708_PROBE ')]
    p = json.loads(line.split(' ', 1)[1])
    failed_id = 'cl829-mtr-womd-s%d-a%04d' % (base['seed'], base['failed_attempt'])
    assert p['attempt'] == failed_id and p['seed'] == base['seed']
    assert p['exit.json'] and p['exit.json']['exit_code'] != 0, p['exit.json']
    assert len(p['native_runs']) == 1, p['native_runs']
    failure, = p['run_failed']
    kind, message = failure['type'], failure['message']
    if kind == 'AcceleratorError':
        assert 'launch timed out' in message and 'launch timed out' in (p['stderr_tail'] or ''), message[:300]
        short = 'CUDA launch timed out'
    elif kind == 'OutOfMemoryError':
        assert 'CUDA out of memory' in message and 'CUDA out of memory' in (p['stderr_tail'] or ''), message[:300]
        short = 'CUDA out of memory'
    else:
        raise AssertionError('failure outside the standing rule: %s %s' % (kind, message[:300]))
    last = failure['last_complete_checkpoint']
    if last is not None:
        row = p['lineage_checkpoints'][-1]
        assert row['checkpoint_sha256'] == last['checkpoint_sha256'] and row['epoch'] == last['epoch']
        assert any(e['checkpoint'] == row['checkpoint_path'] for e in p['nas_archive_complete']), 'origin not archived'
        origin = {'root_id': failed_id, 'checkpoint': row['checkpoint_path'], 'sha256': row['checkpoint_sha256'],
                  'epoch': row['epoch'], 'global_step': row['global_step'], 'run_id': row['run_id']}
        case = 'advance'
        what = 'resume from its last archived checkpoint, epoch %d' % row['epoch']
    else:
        assert not p['lineage_checkpoints'], 'run_failed has no checkpoint but the lineage has one'
        case = 'zero'
        receipt_raw = Path(base['old_receipt_local']).read_bytes()
        assert hashlib.sha256(receipt_raw).hexdigest() == base['old_receipt_sha256']
        job, = [j for j in json.loads(receipt_raw) if j['seed'] == base['seed']]
        origin = job.get('resume') if job['mode'] == 'resume' else None
        what = ('resume again from the same checkpoint, epoch %d' % origin['epoch']) if origin else \
            'no checkpoint was ever published by this seed, so the new attempt trains from epoch 0 (nothing trained is repeated)'
    mode = 'resume' if origin else 'train'
    result = dict(base)
    result.pop('old_receipt_local')
    result.update(failed_run_id=p['native_runs'][0], expect={'case': case, 'mode': mode, 'origin': origin},
                  disposition=('Seed %d attempt %s stopped with %s (%s, last step %s); %s. Standing rule of the user, '
                               '2026-12-07 19:4x; no automatic restart loop.') % (
                      base['seed'], failed_id, short, kind, json.dumps(p.get('last_step')), what))
    with Path(out).open('x', encoding='utf-8') as handle:
        json.dump(result, handle, indent=2, sort_keys=True, ensure_ascii=False)
    print(json.dumps(result['expect'], sort_keys=True))
    print(result['disposition'])


if __name__ == '__main__':
    if sys.argv[1] == 'probe':
        probe(*sys.argv[2:6])
    else:
        facts(*sys.argv[2:5])
