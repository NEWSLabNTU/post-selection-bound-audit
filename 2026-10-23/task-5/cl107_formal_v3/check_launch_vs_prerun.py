# -*- coding: utf-8 -*-
"""CL107 r5 item 4 (review P2): the pre-launch check that ties a formal v3 launch to the prerun that was actually run.
Local only; reads files, writes one result file; changes nothing in run_formal_v3.py or rev10.

Inputs, each a path with its SHA-256 (a file whose bytes differ from the given SHA stops the check):
  prerun   identity.json, workers_verdict.json, config_v3.json, job.json (as a prerun status read saved them)
  launch   the roots table the start will bind (T8_ROOTS_V3.json, signed version) and the formal v3 config the start rule makes
           (FORMAL_CONFIG_v3_DRAFT.json from make_config_diff_v3.py, frozen SHAs as the MADE_AT_START mark)
  plus --prerun-code-sha: the SHA of the job_prerun.py the prerun stdin bound (r6, review v7 R4)
Pass needs all of:
  0. one prerun (r6, review v7 R4): identity and verdict both name the given job.json (job_sha256), the given config
     (config_sha256), the bound prerun code (prerun_code_sha256) and the same run_id; the verdict names the given identity.json
     (identity_sha256); job.json binds the same job_prerun.py;
  1. identity.json state identity_passed, and its config_sha256 is the SHA of the given config_v3.json;
  2. workers_verdict.json state workers4_confirmed; or (r8, user ruling 2026-11-08 11:04) another state together with
     --workers-ruling PATH SHA (WORKERS4_RULING_BINDING.json): its entry named by launch_check_prerun must name exactly the given
     verdict and identity files (SHA-256), their run_id and the given verdict state, and the ruling file it binds must have, on
     disk, the SHA-256 the binding records;
  3. the launch roots equal the roots the prerun job read, root for root and in order, except each root's basis.sha256
     (the signed addendum's SHA), which in the launch table must be a full SHA-256;
  4. the launch config equals the config the prerun resolved, field for field, except frozen_h_manifest.sha256 and
     frozen_root_record.sha256 (made at the start by the a4 rule); on the launch side both must be the MADE_AT_START mark,
     checked on their own even where they equal the prerun side (r6, review v7 R4).
Any other difference (a root, an artifact or file_list SHA, order-relevant config, source bindings, workers, ...) fails.
usage: python -B check_launch_vs_prerun.py --identity P SHA --verdict P SHA --prerun-config P SHA --prerun-job P SHA
                                           --launch-roots P SHA --launch-config P SHA --prerun-code-sha SHA
                                           [--workers-ruling P SHA] [--out FILE]
exit: 0 passed; 1 failed (differences listed); 3 an input could not be used."""
import argparse
import hashlib
import json
import os
import re
import sys

T5 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # relative ruling paths in a binding resolve against task-5

SHA_RE = re.compile(r'^[0-9a-f]{64}$')
FROZEN_MARK = 'MADE_AT_START_FROM_THE_FILE_LISTS'
ALLOWED_CONFIG_PATHS = ('fields.frozen_h_manifest.value.sha256', 'fields.frozen_root_record.value.sha256')
ALLOWED_ROOT_FIELD = 'basis.sha256'


class InputError(Exception):
    pass


def load(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise InputError('%s: SHA-256 %s, given %s' % (path, got, want))
    return json.loads(data.decode('utf-8')), got


def flatten(value, prefix, out):
    if isinstance(value, dict):
        if not value:
            out[prefix] = {}
        for k in sorted(value):
            flatten(value[k], '%s.%s' % (prefix, k) if prefix else k, out)
    elif isinstance(value, list):
        if not value:
            out[prefix] = []
        for i, x in enumerate(value):
            flatten(x, '%s[%d]' % (prefix, i), out)
    else:
        out[prefix] = value
    return out


def diff_paths(a, b):
    fa, fb = flatten(a, '', {}), flatten(b, '', {})
    return [k for k in sorted(set(fa) | set(fb)) if fa.get(k, '<absent>') != fb.get(k, '<absent>')]


def provenance_problems(identity, verdict, prerun_job, shas, prerun_code_sha):
    """r6 (review v7 R4): the four prerun files belong to one prerun.  shas: SHA-256 of the given identity, config and job files."""
    problems = []
    want = {'job_sha256': shas['prerun-job'], 'config_sha256': shas['prerun-config'], 'prerun_code_sha256': prerun_code_sha}
    for name, doc in (('identity', identity), ('verdict', verdict)):
        for key, value in want.items():
            if doc.get(key) != value:
                problems.append('%s %s %r, expected %s' % (name, key, doc.get(key), value))
    if verdict.get('identity_sha256') != shas['identity']:
        problems.append('verdict identity_sha256 %r, the given identity.json is %s' % (verdict.get('identity_sha256'), shas['identity']))
    if not identity.get('run_id') or verdict.get('run_id') != identity.get('run_id'):
        problems.append('run_id differs: identity %r, verdict %r' % (identity.get('run_id'), verdict.get('run_id')))
    if (prerun_job.get('files') or {}).get('job_prerun.py') != prerun_code_sha:
        problems.append('job.json binds job_prerun.py %r, expected %s' % ((prerun_job.get('files') or {}).get('job_prerun.py'), prerun_code_sha))
    return problems


def file_sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def ruling_path(binding):
    path = (binding.get('ruling') or {}).get('path') or ''
    return path if os.path.isabs(path) else os.path.join(T5, path)


def workers_ruling_problems(verdict, identity, shas, binding, ruling_file_sha):
    """r8: a verdict other than workers4_confirmed passes only through the bound user ruling.  binding: the parsed
    WORKERS4_RULING_BINDING.json; ruling_file_sha: SHA-256 of the ruling file on disk now (None if unreadable)."""
    problems = []
    name = binding.get('launch_check_prerun')
    entries = [e for e in binding.get('covered_preruns') or [] if e.get('phase') == name]
    if len(entries) != 1:
        return ['workers ruling binding names launch_check_prerun %r with %d entries' % (name, len(entries))]
    e = entries[0]
    if (e.get('verdict') or {}).get('sha256') != shas.get('verdict'):
        problems.append('workers ruling names verdict %r, the given workers_verdict.json is %s' % ((e.get('verdict') or {}).get('sha256'), shas.get('verdict')))
    if (e.get('identity') or {}).get('sha256') != shas.get('identity'):
        problems.append('workers ruling names identity %r, the given identity.json is %s' % ((e.get('identity') or {}).get('sha256'), shas.get('identity')))
    if not e.get('run_id') or e.get('run_id') != verdict.get('run_id') or e.get('run_id') != identity.get('run_id'):
        problems.append('workers ruling names run_id %r; verdict %r, identity %r' % (e.get('run_id'), verdict.get('run_id'), identity.get('run_id')))
    if e.get('verdict_state') != verdict.get('state'):
        problems.append('workers ruling covers verdict state %r, the given verdict is %r' % (e.get('verdict_state'), verdict.get('state')))
    want = (binding.get('ruling') or {}).get('sha256')
    if not want or ruling_file_sha != want:
        problems.append('workers ruling file %s has SHA-256 %r on disk, the binding records %r' % (ruling_path(binding), ruling_file_sha, want))
    return problems


def check(identity, verdict, prerun_config, prerun_config_sha, prerun_job, launch_roots, launch_config, shas=None, prerun_code_sha=None,
          workers_ruling=None, ruling_file_sha=None):
    """Pure rule; returns (problems, allowed differences seen).  shas / prerun_code_sha: see provenance_problems (required).
    workers_ruling / ruling_file_sha: see workers_ruling_problems (r8; only consulted when the verdict is not workers4_confirmed)."""
    problems, allowed = [], []
    if shas is None or prerun_code_sha is None:
        problems.append('provenance inputs (file SHAs, bound prerun code SHA) not given')
    else:
        problems += provenance_problems(identity, verdict, prerun_job, shas, prerun_code_sha)
    launch_flat = flatten(launch_config, '', {})
    for path in ALLOWED_CONFIG_PATHS:  # r6: required on their own, whatever the prerun side holds
        if launch_flat.get(path) != FROZEN_MARK:
            problems.append('launch config %s is %r, not the start-made mark %s' % (path, launch_flat.get(path), FROZEN_MARK))
    if identity.get('state') != 'identity_passed':
        problems.append('prerun identity state %r, needed identity_passed' % (identity.get('state'),))
    if identity.get('config_sha256') != prerun_config_sha:
        problems.append('identity.json names config %r, the given config_v3.json is %s' % (identity.get('config_sha256'), prerun_config_sha))
    if verdict.get('state') != 'workers4_confirmed':
        if workers_ruling is None:
            problems.append('prerun workers verdict %r, needed workers4_confirmed or a bound workers ruling (--workers-ruling)' % (verdict.get('state'),))
        else:
            problems += workers_ruling_problems(verdict, identity, shas or {}, workers_ruling, ruling_file_sha)
            if not problems:
                allowed.append('workers verdict %r accepted through the bound user ruling' % (verdict.get('state'),))
    tested, launch = prerun_job.get('roots') or [], launch_roots.get('roots') or []
    if [r.get('root_id') for r in tested] != [r.get('root_id') for r in launch]:
        problems.append('roots differ in membership or order: tested %s, launch %s' % ([r.get('root_id') for r in tested], [r.get('root_id') for r in launch]))
    else:
        for t, l in zip(tested, launch):
            for path in diff_paths(t, l):
                if path == ALLOWED_ROOT_FIELD:
                    allowed.append('%s: %s' % (t['root_id'], path))
                else:
                    problems.append('%s: root field %s differs between the prerun and the launch' % (t['root_id'], path))
            if not SHA_RE.match(str((l.get('basis') or {}).get('sha256'))):
                problems.append('%s: the launch basis SHA %r is not a signed full SHA-256' % (l.get('root_id'), (l.get('basis') or {}).get('sha256')))
    for path in diff_paths(prerun_config, launch_config):
        if path in ALLOWED_CONFIG_PATHS:
            allowed.append('config %s' % path)  # the mark itself is required above
        else:
            problems.append('config %s differs between the prerun and the launch' % path)
    return problems, allowed


def main(argv=None):
    ap = argparse.ArgumentParser()
    for name in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config'):
        ap.add_argument('--' + name, nargs=2, metavar=('PATH', 'SHA256'), required=True)
    ap.add_argument('--prerun-code-sha', required=True, help='SHA-256 of the job_prerun.py the prerun stdin bound')
    ap.add_argument('--workers-ruling', nargs=2, metavar=('PATH', 'SHA256'), default=None, help='WORKERS4_RULING_BINDING.json (r8)')
    ap.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    try:
        docs = {k: load(*getattr(a, k.replace('-', '_'))) for k in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config')}
    except (OSError, ValueError, InputError) as exc:
        print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    shas = {k: v[1] for k, v in docs.items()}
    binding, ruling_sha = None, None
    if a.workers_ruling:
        try:
            docs['workers-ruling'] = load(*a.workers_ruling)  # (doc, sha), as every other input
            binding = docs['workers-ruling'][0]
        except (OSError, ValueError, InputError) as exc:
            print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
            return 3
        try:
            ruling_sha = file_sha(ruling_path(binding))
        except OSError:
            ruling_sha = None
    problems, allowed = check(docs['identity'][0], docs['verdict'][0], docs['prerun-config'][0], docs['prerun-config'][1], docs['prerun-job'][0],
                              docs['launch-roots'][0], docs['launch-config'][0], shas, a.prerun_code_sha, binding, ruling_sha)
    result = {'schema': 'cl107-launch-vs-prerun-v1', 'passed': not problems, 'problems': problems, 'allowed_differences': allowed,
              'inputs': {k: {'path': getattr(a, k.replace('-', '_'))[0], 'sha256': v[1]} for k, v in docs.items()}, 'prerun_code_sha256': a.prerun_code_sha,
              'workers_ruling_file_sha256_on_disk': ruling_sha,
              'note': 'attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test'}
    data = (json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    if a.out:
        with open(a.out, 'xb') as fh:
            fh.write(data)
    sys.stdout.write(data.decode('utf-8'))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
