"""Read the failure facts of a stopped seed-06 attempt from its saved probe output and write them to a facts file.

Prepared 2026-12-07 for the night watch (a0012 -> a0013). The probe is probe_a00NN_exit_readback.sh sent through
ssh_log.py; this script reads only that saved stdout. It checks what the manual resumes checked in #6150/#6179:
driver and child absent, child exit code 1, exactly one run_failed of type AcceleratorError with the launch-timeout
message, completed epoch beyond the previous resume point and below 40, RUN_LINEAGE last row equal to the
run_failed checkpoint, the NAS archive of that checkpoint completed in one attempt, the checkpoint and its tensor
digests listed and no next-epoch file. The NAS replica itself is qualified again on 241 by prepare_resume<k+1>.py.

usage: python -B facts13_from_probe.py --probe-call N --attempt K --pids DRIVER,CHILD --resume-epoch E0 --out FILE
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())


def section(lines, title):
    """Lines after '== <title>' up to the next '== ' header."""
    out, inside = [], False
    for line in lines:
        if line.startswith('== '):
            if inside:
                break
            inside = line.startswith('== ' + title)
            continue
        if inside:
            out.append(line)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--probe-call', required=True, type=int)
    ap.add_argument('--attempt', required=True, type=int)
    ap.add_argument('--pids', required=True)
    ap.add_argument('--resume-epoch', required=True, type=int)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    path = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.241/stdout.txt' % a.probe_call)
    raw = path.read_bytes()
    text = raw.decode('utf-8', 'replace')
    lines = text.splitlines()
    root_id = 'cl829-mtr-womd-s20261006-a%04d' % a.attempt
    problems = []

    def need(ok, what):
        if not ok:
            problems.append(what)

    need('PROBE_A%04d_END' % a.attempt in text, 'end marker')
    for pid in a.pids.split(','):
        need('%s absent' % pid in section(lines, 'driver and child presence'), 'process %s absent' % pid)
    exit_text = '\n'.join(section(lines, 's20261006 exit'))
    need(re.search(r'"exit_code":\s*1\b', exit_text) is not None, 'child exit code 1')
    failed = [l for l in section(lines, 'run_failed') if l.startswith('{')]
    need(len(failed) == 1, 'exactly one run_failed line (found %d)' % len(failed))
    f = failed[0] if failed else ''
    need('"type":"AcceleratorError"' in f, 'run_failed type AcceleratorError')
    need('launch timed out and was terminated' in f, 'run_failed launch-timeout message')
    m_epoch = re.search(r'^\{"completed_epochs":(\d+),', f)
    m_lcc = re.search(r'"last_complete_checkpoint":\{"checkpoint_path":"([^"]+)","checkpoint_sha256":"([0-9a-f]{64})"[^}]*?"global_step":(\d+)', f)
    need(m_epoch is not None and m_lcc is not None, 'run_failed epoch and checkpoint fields')
    facts = {}
    if m_epoch and m_lcc:
        e, ckpt, csha, step = int(m_epoch.group(1)), m_lcc.group(1), m_lcc.group(2), int(m_lcc.group(3))
        need(a.resume_epoch < e < 40, 'completed epoch %d beyond resume epoch %d and below 40' % (e, a.resume_epoch))
        need(('/runs/%s/checkpoints/epoch=%03d-' % (root_id, e)) in ckpt, 'checkpoint path names epoch %d of %s' % (e, root_id))
        runs = [l.split()[-1] for l in section(lines, 'native runs') if re.fullmatch(r'[0-9a-f]{32}', l.split()[-1] if l.split() else '')]
        need(len(runs) == 1, 'exactly one native run dir (found %s)' % runs)
        run_id = runs[0] if runs else None
        lineage = [l for l in section(lines, 'lineage') if l.startswith('{')]
        last = lineage[-1] if lineage else ''
        for piece in ('"kind":"checkpoint_complete"', '"checkpoint_path":"%s"' % ckpt, '"checkpoint_sha256":"%s"' % csha,
                      '"epoch":%d,' % e, '"global_step":%d' % step, '"root_id":"%s"' % root_id, '"run_id":"%s"' % run_id):
            need(piece in last, 'lineage last row has %s' % piece)
        archives = [json.loads(l) for l in section(lines, 'nas_archive_complete') if l.startswith('{')]
        mine = [x for x in archives if x.get('checkpoint') == ckpt]
        need(len(mine) == 1 and mine[0].get('attempts') == 1, 'one nas_archive_complete with attempts 1 for the checkpoint')
        listing = '\n'.join(section(lines, 'checkpoints'))
        name = ckpt.rsplit('/', 1)[1]
        need((' ' + name + '\n') in (listing + '\n') and (' ' + name + '.tensor_digests.json') in listing, 'checkpoint and digests listed')
        need(('epoch=%03d-' % (e + 1)) not in listing, 'no epoch %d file' % (e + 1))
        facts = {'attempt': a.attempt, 'root_id': root_id, 'run_id': run_id, 'completed_epochs': e, 'global_step': step,
                 'checkpoint_path': ckpt, 'checkpoint_sha256': csha,
                 'nas_archive_epochs': sorted(int(x['checkpoint'].rsplit('epoch=', 1)[1][:3]) for x in archives),
                 'probe_call': a.probe_call, 'probe_stdout_sha256': hashlib.sha256(raw).hexdigest()}
    for p in problems:
        print('PROBLEM', p)
    if problems:
        print('RESULT FAIL %d problems; no facts file written' % len(problems))
        return 1
    with open(a.out, 'x', encoding='utf-8') as handle:
        json.dump(facts, handle, indent=2, sort_keys=True)
        handle.write('\n')
    print('FACTS', json.dumps(facts, sort_keys=True))
    print('RESULT PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
