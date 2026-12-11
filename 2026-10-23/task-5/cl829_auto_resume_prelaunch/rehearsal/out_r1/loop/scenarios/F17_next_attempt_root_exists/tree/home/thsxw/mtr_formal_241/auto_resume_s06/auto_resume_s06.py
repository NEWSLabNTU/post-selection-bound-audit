"""CL829 MTR WOMD seed 20261006 on 241: server-side automatic resume supervisor.

PREPARED ONLY. Deploy only after the owner has signed the release; nothing in this file runs by itself.

It repeats the manual recovery used for a0010 -> a0011 -> a0012 in session "MTR WOMD（241）", step for step:

1. wait until the finite serial driver of the current attempt k ends (fr<k>/serial_exit.json);
2. accept only the seed-06 preserve message with a CUDA launch-timeout run_failed;
3. read the failed attempt's published facts (run_failed, RUN_LINEAGE last row, nas_archive_complete, tensor-digest
   sidecar and NAS replica, no next-epoch checkpoint, package/receipt/driver bindings);
4. render attempt k+1 (prepare_resume, run_three_seeds_nas.py, stage, launch, verify) from attempt k's files with the
   same simultaneous-replacement mappings as make_recovery12.py / make_launch12.py, then check the rendering;
5. run the stage script (it runs prepare_resume<k+1>.py, the existing qualification flow), compare the new package
   documents with attempt k's documents against a fixed allow-list;
6. run the launch+verify script (finite driver submit and the bounded 700 s startup readback);
7. write the resume record, append the log, and update the live pointer CURRENT.json.

Anything outside that procedure stops the supervisor with STOPPED.json. It never sends a signal, never restarts or
edits a training process, never retries a failed step, never deletes a file, and handles seed 20261006 only.

usage (deployment only, after signature):
  /usr/bin/python3 -I -S -B auto_resume_s06.py run STATE_DIR
"""
import base64
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

ROOT = '/home/thsxw/mtr_formal_241'
SEED = 20261006
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
BUS = '00000000:04:00.0'
ADMIT_MIB = 22528                      # inherited admission rule of run_three_seeds_nas.py wait_for_card
MIN_FREE_BYTES = 50 * 2 ** 30          # inherited from the manual stage script
MAX_AUTO_RESUMES = 6
POLL_S = 60
EXIT_SETTLE_S = 180
GPU_POLL_S = 300
GPU_WAIT_MAX_S = 6 * 3600
STAGE_TIMEOUT_S = 900
LAUNCH_TIMEOUT_S = 1500                # submit + verify loop of at most 700 s + readings
BINDING = '62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb'
PRESERVE = "RuntimeError('Preserve failed seed without automatic restart: 20261006')"
TIMEOUT_TEXT = 'the launch timed out and was terminated'
ORDINALS = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh', 'Eighth', 'Ninth', 'Tenth',
            'Eleventh', 'Twelfth']
DOCS = ('TARGET_NAS_PARSE_RECEIPT.json', 'MTR_WOMD_S20261006_NAS.json', 'MTR_WOMD_S20261007_NAS.json',
        'MTR_WOMD_S20261008_NAS.json', 'application_nas.json', 'registration_s20261006_nas.json',
        'restart_s20261006_nas.json')
TEMPLATE_KINDS = ('prepare', 'driver', 'stage', 'launch', 'verify', 'read_current')


class Stop(Exception):
    """A condition outside the manual procedure: record it and end the supervisor."""

    def __init__(self, reason, **details):
        Exception.__init__(self, reason)
        self.reason = reason
        self.details = details


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def ident(k):
    return 'cl829-mtr-womd-s20261006-a%04d' % k


def template_names(k):
    return {'prepare': 'prepare_resume%d.py' % k, 'driver': 'run_three_seeds_nas.py',
            'stage': 'stage_and_prepare%d.sh' % k, 'launch': 'launch_resume%d.sh' % k,
            'verify': 'verify_progress%d.sh' % k, 'read_current': 'read_current.sh'}


# ---------------------------------------------------------------------------------------------- host access


class Host(object):
    """Every filesystem, process, GPU and subprocess access of the supervisor goes through this object."""

    def p(self, logical):
        return Path(logical)

    def now(self):
        return time.time()

    def sleep(self, seconds):
        time.sleep(seconds)

    def alive(self, record):
        try:
            fields = Path('/proc', str(record['pid']), 'stat').read_text().rsplit(')', 1)[1].split()
        except (OSError, ProcessLookupError, IndexError):
            return False
        if fields[19] != str(record['start_ticks']):
            return False
        if record.get('boot_id') and Path('/proc/sys/kernel/random/boot_id').read_text().strip() != record['boot_id']:
            return False
        return True

    def identity(self, pid):
        fields = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
        return {'pid': pid, 'start_ticks': fields[19],
                'boot_id': Path('/proc/sys/kernel/random/boot_id').read_text().strip()}

    def task_processes(self, watched):
        found = []
        for p in Path('/proc').iterdir():
            if not p.name.isdecimal():
                continue
            try:
                if p.stat().st_uid != os.getuid():
                    continue
                args = [v.decode('utf8', 'replace') for v in (p / 'cmdline').read_bytes().split(b'\0') if v]
                if any(a in watched for a in args):
                    found.append(int(p.name))
            except (FileNotFoundError, ProcessLookupError, PermissionError):
                continue
        return found

    def card(self):
        raw = subprocess.check_output(['nvidia-smi', '-i', GPU,
                                       '--query-gpu=uuid,pci.bus_id,memory.used,memory.free,utilization.gpu',
                                       '--format=csv,noheader,nounits'], text=True, timeout=120).strip()
        return [field.strip() for field in raw.split(',')]

    def disk_free(self):
        return shutil.disk_usage(ROOT).free

    def run_bash(self, script, out, err, timeout):
        """Run one rendered script; return its exit code, or None if it has not ended by the deadline.

        No signal is sent on expiry: the script is left to finish by itself and the supervisor stops."""
        with open(str(out), 'xb') as o, open(str(err), 'xb') as e:
            proc = subprocess.Popen(['/bin/bash', str(script)], cwd='/home/thsxw', stdin=subprocess.DEVNULL,
                                    stdout=o, stderr=e)
            deadline = time.monotonic() + timeout
            while proc.poll() is None:
                if time.monotonic() > deadline:
                    return None
                time.sleep(5)
            return proc.returncode


# ------------------------------------------------------------------------------------------------ helpers


def jread(host, logical):
    return json.loads(host.p(logical).read_bytes())


def jlines(host, logical):
    return [json.loads(line) for line in host.p(logical).read_bytes().splitlines()]


def last_line(host, logical):
    path = host.p(logical)
    with path.open('rb') as handle:
        handle.seek(max(0, path.stat().st_size - 65536))
        return json.loads(handle.read().splitlines()[-1])


def fsha(host, logical):
    return sha_bytes(host.p(logical).read_bytes())


def adapt(text, mapping):
    # The function of make_recovery12.py / make_launch12.py: simultaneous replacement, longest key first.
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)),
                  lambda m: mapping[m.group()], text)


def write_new(path, raw):
    with open(str(path), 'xb') as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())


def write_json_new(path, value):
    write_new(path, (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8'))


def replace_json(path, value):
    path = Path(path)
    tmp = path.with_name('%s.%d.%d.tmp' % (path.name, os.getpid(), int(time.time() * 1e6)))
    write_json_new(tmp, value)
    os.replace(str(tmp), str(path))


def append_log(state, value):
    with (Path(state) / 'log.jsonl').open('a', encoding='utf-8') as handle:
        handle.write(json.dumps(value, sort_keys=True, ensure_ascii=False) + '\n')
        handle.flush()
        os.fsync(handle.fileno())


def changed_lines(old, new):
    a, b = old.split('\n'), new.split('\n')
    if len(a) != len(b):
        return None
    return [i for i in range(len(a)) if a[i] != b[i]]


HEX = re.compile(r'[0-9a-f]{16,}')


def hex_tokens_ok(template, rendered, mapping):
    """Every long hex token of the rendered text is either an unmapped token of the template or a mapped value."""
    keys = set(mapping)
    allowed = set(t for t in HEX.findall(template) if t not in keys) | set(v for v in mapping.values() if HEX.fullmatch(v))
    return sorted(set(t for t in HEX.findall(rendered) if t not in allowed))


# ----------------------------------------------------------------------------------- step 3: failure facts


def gather_failure(host, k, prev, cur):
    """Published facts of failed attempt k, checked as the manual resume checked them (#6150, #6179)."""
    work = '%s/fr%d' % (ROOT, k)
    root = '%s/runs/%s' % (ROOT, ident(k))
    child_exit = jread(host, work + '/s20261006/exit.json')
    if child_exit.get('exit_code') != 1:
        raise Stop('child_exit_not_1', child_exit=child_exit)
    runs = sorted(x.name for x in host.p(root + '/runs').iterdir() if x.is_dir())
    if len(runs) != 1:
        raise Stop('native_run_count_not_1', runs=runs)
    run_id = runs[0]
    rundir = root + '/runs/' + run_id
    events = jlines(host, rundir + '/run_events.jsonl')
    failed = [e for e in events if e.get('kind') == 'run_failed']
    if len(failed) != 1:
        raise Stop('run_failed_count_not_1', count=len(failed))
    failure = failed[0]
    if failure.get('type') != 'AcceleratorError' or TIMEOUT_TEXT not in str(failure.get('message', '')):
        raise Stop('failure_type_outside_scope', type=failure.get('type'), message=str(failure.get('message'))[:400])
    done = failure.get('completed_epochs')
    lcc = failure.get('last_complete_checkpoint') or {}
    if not isinstance(done, int) or done <= prev['completed_epochs']:
        raise Stop('no_new_published_checkpoint', completed_epochs=done, previous_completed_epochs=prev['completed_epochs'])
    if done >= 40:
        raise Stop('failure_after_final_epoch', completed_epochs=done)
    rows = jlines(host, root + '/RUN_LINEAGE.jsonl')
    last = rows[-1]
    expect = {'kind': 'checkpoint_complete', 'epoch': done, 'global_step': lcc.get('global_step'),
              'checkpoint_sha256': lcc.get('checkpoint_sha256'), 'checkpoint_path': lcc.get('checkpoint_path'),
              'root_id': ident(k), 'run_id': run_id}
    differing = dict((key, last.get(key)) for key, value in expect.items() if last.get(key) != value)
    if differing or lcc.get('epoch') != done:
        raise Stop('lineage_last_row_mismatch', differing=differing, run_failed_checkpoint=lcc)
    archives = [e for e in events if e.get('kind') == 'nas_archive_complete']
    if not archives or archives[-1].get('checkpoint') != lcc['checkpoint_path'] or archives[-1].get('attempts') != 1:
        raise Stop('nas_archive_not_complete_once', last_archive=archives[-1] if archives else None)
    ckpt = lcc['checkpoint_path']
    missing = [x for x in (ckpt, ckpt + '.tensor_digests.json') if not host.p(x).is_file()]
    if missing:
        raise Stop('checkpoint_missing', missing=missing)
    sidecar = jread(host, ckpt + '.tensor_digests.json')
    missing = [x for x in (sidecar['replica'], sidecar['replica'] + '.tensor_digests.json') if not host.p(x).is_file()]
    if missing:
        raise Stop('replica_missing', missing=missing)
    if host.p(ckpt).stat().st_size != host.p(sidecar['replica']).stat().st_size:
        raise Stop('replica_size_differs', checkpoint=ckpt, replica=sidecar['replica'])
    if host.p(ckpt + '.tensor_digests.json').read_bytes() != host.p(sidecar['replica'] + '.tensor_digests.json').read_bytes():
        raise Stop('replica_tensor_receipt_differs', checkpoint=ckpt)
    nxt = sorted(x.name for x in host.p(root + '/checkpoints').glob('epoch=%03d*' % (done + 1)))
    if nxt:
        raise Stop('next_epoch_checkpoint_present', files=nxt)
    pkg = '%s/evo_nas_cuda_recovery%d' % (ROOT, k)
    config_sha = fsha(host, pkg + '/MTR_WOMD_S20261006_NAS.json')
    receipt_sha = fsha(host, pkg + '/TARGET_NAS_PARSE_RECEIPT.json')
    driver_sha = fsha(host, '%s/nas_cuda_recovery%d/run_three_seeds_nas.py' % (ROOT, k))
    launch = jread(host, work + '/serial_launch.json')
    bound = (cur['config_sha256'], cur['receipt_sha256'], cur['driver_sha256'])
    if (config_sha, receipt_sha, driver_sha) != bound or launch.get('parse_receipt_sha256') != receipt_sha \
            or launch.get('script_sha256') != driver_sha:
        raise Stop('attempt_binding_differs', observed=[config_sha, receipt_sha, driver_sha], bound=list(bound),
                   serial_launch=[launch.get('parse_receipt_sha256'), launch.get('script_sha256')])
    step = last_line(host, rundir + '/step_log_rank0.jsonl')
    epochs = sorted(int(e['checkpoint'].rsplit('epoch=', 1)[1][:3]) for e in archives)
    return {'attempt': k, 'run_id': run_id, 'completed_epochs': done, 'global_step': lcc['global_step'],
            'checkpoint_path': ckpt, 'checkpoint_sha256': lcc['checkpoint_sha256'], 'config_sha256': config_sha,
            'receipt_sha256': receipt_sha, 'driver_sha256': driver_sha, 'child_exit': child_exit,
            'last_step': {'epoch': step.get('epoch'), 'batch_idx': step.get('batch_idx'), 'global_step': step.get('global_step')},
            'lineage_row': last,
            'nas_archive': {'attempts': archives[-1]['attempts'], 'replica': archives[-1].get('checkpoint_replica'),
                            'source_bytes': archives[-1].get('source_bytes')},
            'nas_archive_epochs': epochs, 'failure_message': str(failure.get('message'))[:400]}


# ----------------------------------------------------------------------------------------- step 4: render


def prepare_map(k, prev, fac, j):
    a, b = prev, fac
    ea, eb = a['completed_epochs'], b['completed_epochs']
    return {'evo_nas_cuda_recovery%d' % (k - 1): 'evo_nas_cuda_recovery%d' % k,
            'evo_nas_cuda_recovery%d' % k: 'evo_nas_cuda_recovery%d' % (k + 1),
            'a%04d' % (k - 1): 'a%04d' % k, 'a%04d' % k: 'a%04d' % (k + 1), 'fr%d' % (k - 1): 'fr%d' % k,
            a['run_id']: b['run_id'], a['config_sha256']: b['config_sha256'],
            a['receipt_sha256']: b['receipt_sha256'], a['checkpoint_sha256']: b['checkpoint_sha256'],
            '==%d' % ea: '==%d' % eb, "'epoch':%d" % ea: "'epoch':%d" % eb,
            "'completed_epoch':%d" % ea: "'completed_epoch':%d" % eb,
            str(a['global_step']): str(b['global_step']), 'epoch=%03d' % (ea + 1): 'epoch=%03d' % (eb + 1),
            '%s CUDA launch-timeout interruption' % ORDINALS[j]: '%s CUDA launch-timeout interruption' % ORDINALS[j + 1],
            'epoch%d, repeat incomplete epoch%d' % (ea, ea + 1): 'epoch%d, repeat incomplete epoch%d' % (eb, eb + 1)}


def driver_map(k):
    return {'evo_nas_cuda_recovery%d' % k: 'evo_nas_cuda_recovery%d' % (k + 1), 'fr%d' % k: 'fr%d' % (k + 1)}


def read_current_map(k):
    return {'fr%d' % k: 'fr%d' % (k + 1), 'a%04d' % k: 'a%04d' % (k + 1)}


def stage_map(k):
    return {'nas_cuda_recovery%d' % (k - 1): 'nas_cuda_recovery%d' % k,
            'nas_cuda_recovery%d' % k: 'nas_cuda_recovery%d' % (k + 1),
            'evo_nas_cuda_recovery%d' % (k - 1): 'evo_nas_cuda_recovery%d' % k,
            'evo_nas_cuda_recovery%d' % k: 'evo_nas_cuda_recovery%d' % (k + 1),
            'fr%d' % (k - 1): 'fr%d' % k, 'prepare_resume%d.py' % k: 'prepare_resume%d.py' % (k + 1),
            'CL829_PREP%d' % k: 'CL829_PREP%d' % (k + 1)}


def launch_map(k, prev, fac, cur, new_receipt, new_driver, j):
    return {'evo_nas_cuda_recovery%d' % (k - 1): 'evo_nas_cuda_recovery%d' % k,
            'evo_nas_cuda_recovery%d' % k: 'evo_nas_cuda_recovery%d' % (k + 1),
            'nas_cuda_recovery%d' % (k - 1): 'nas_cuda_recovery%d' % k,
            'nas_cuda_recovery%d' % k: 'nas_cuda_recovery%d' % (k + 1),
            'fr%d' % (k - 1): 'fr%d' % k, 'fr%d' % k: 'fr%d' % (k + 1),
            cur['receipt_sha256']: new_receipt, cur['driver_sha256']: new_driver,
            '%s CUDA-timeout' % ORDINALS[j]: '%s CUDA-timeout' % ORDINALS[j + 1],
            'epoch%d' % prev['completed_epochs']: 'epoch%d' % fac['completed_epochs']}


def verify_map(k, prev, fac, cur, new_config):
    ea, eb = prev['completed_epochs'], fac['completed_epochs']
    sa, sb = prev['global_step'], fac['global_step']
    return {'fr%d' % k: 'fr%d' % (k + 1), 'a%04d' % k: 'a%04d' % (k + 1),
            'evo_nas_cuda_recovery%d' % (k - 1): 'evo_nas_cuda_recovery%d' % k,
            "step['epoch']==%d" % (ea + 1): "step['epoch']==%d" % (eb + 1), str(sa + 2): str(sb + 2),
            str(sa): str(sb), "first['epoch']==%d" % (ea + 1): "first['epoch']==%d" % (eb + 1),
            "at_completed_epoch']==%d" % ea: "at_completed_epoch']==%d" % eb,
            cur['config_sha256']: new_config}


def checked(kind, template, mapping, reference):
    rendered = adapt(template, mapping)
    bad = hex_tokens_ok(template, rendered, mapping)
    if bad:
        raise Stop('render_hex_token_corrupted', kind=kind, tokens=bad[:8])
    lines = changed_lines(template, rendered)
    if reference is not None and lines != reference:
        raise Stop('render_changed_lines_differ', kind=kind, observed=lines, reference=reference)
    missing = [key for key in mapping if key not in template]
    if missing:
        raise Stop('render_key_absent_from_template', kind=kind, keys=missing)
    return rendered


def render_stage(k, template, files):
    mapping = stage_map(k)
    lines = template.split('\n')
    at = [i for i, line in enumerate(lines) if line.startswith('files=')]
    if len(at) != 1:
        raise Stop('stage_template_files_line', count=len(at))
    out = []
    for i, line in enumerate(lines):
        out.append('files=' + repr(files) if i == at[0] else adapt(line, mapping))
    rendered = '\n'.join(out)
    rest_t = '\n'.join(l for i, l in enumerate(lines) if i != at[0])
    rest_r = '\n'.join(l for i, l in enumerate(out) if i != at[0])
    bad = hex_tokens_ok(rest_t, rest_r, mapping)
    if bad:
        raise Stop('render_hex_token_corrupted', kind='stage', tokens=bad[:8])
    expected = sorted(set([at[0]] + [i for i, l in enumerate(lines) if any(key in l for key in mapping)]))
    if changed_lines(template, rendered) != expected:
        raise Stop('render_changed_lines_differ', kind='stage', observed=changed_lines(template, rendered), reference=expected)
    return rendered


def render_first(k, prev, fac, cur, templates, reference):
    """prepare, driver, read_current and stage of attempt k+1 (before the stage runs)."""
    j = cur['ordinal_index']
    if j + 1 >= len(ORDINALS):
        raise Stop('ordinal_list_exhausted', index=j)
    out = {}
    out['prepare'] = checked('prepare', templates['prepare'], prepare_map(k, prev, fac, j), reference.get('prepare'))
    out['driver'] = checked('driver', templates['driver'], driver_map(k), reference.get('driver'))
    out['read_current'] = checked('read_current', templates['read_current'], read_current_map(k), reference.get('read_current'))
    for kind in ('prepare', 'driver'):
        compile(out[kind].encode(), kind, 'exec')
    files = {}
    for name, kind in (('prepare_resume%d.py' % (k + 1), 'prepare'), ('run_three_seeds_nas.py', 'driver')):
        raw = out[kind].encode()
        files[name] = {'sha256': sha_bytes(raw), 'base64': base64.b64encode(raw).decode()}
    out['stage'] = render_stage(k, templates['stage'], files)
    return out


def render_second(k, prev, fac, cur, templates, reference, new_receipt, new_driver, new_config):
    j = cur['ordinal_index']
    launch = checked('launch', templates['launch'], launch_map(k, prev, fac, cur, new_receipt, new_driver, j), reference.get('launch'))
    verify = checked('verify', templates['verify'], verify_map(k, prev, fac, cur, new_config), reference.get('verify'))
    return {'launch': launch, 'verify': verify,
            'launch_verify': launch + 'echo CL829_SUBMIT%d_DONE\n' % (k + 1) + verify + 'echo CL829_VERIFY%d_END\n' % (k + 1)}


# ------------------------------------------------------------------------------ step 5: document allow-list


def doc_diff(a, b, path=''):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(set(a) | set(b)):
            if key not in a:
                out.append(('added', path + '/' + key))
            elif key not in b:
                out.append(('removed', path + '/' + key))
            else:
                out += doc_diff(a[key], b[key], path + '/' + key)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            out += doc_diff(x, y, path + '[%d]' % i)
    elif a != b:
        out.append(('changed', path))
    return out


ALLOWED = {
    'TARGET_NAS_PARSE_RECEIPT.json': [r'\[[012]\]/config/(path|sha256)', r'\[0\]/resume/(checkpoint|epoch|global_step|root_id|run_id|sha256)'],
    'MTR_WOMD_S20261006_NAS.json': [r'/fields/controlled_stop/value/control_path', r'/fields/formal_run_application/value/(path|sha256)',
                                    r'/fields/output_dir/value', r'/fields/parent_roots/value', r'/fields/run_identity/value',
                                    r'/fields/verification_roots/value', r'/mtr/mount_status_path', r'/mtr/restart/(path|sha256)'],
    'MTR_WOMD_S20261007_NAS.json': [r'/fields/formal_run_application/value/(path|sha256)'],
    'MTR_WOMD_S20261008_NAS.json': [r'/fields/formal_run_application/value/(path|sha256)'],
    'application_nas.json': [r'/runs\[0\]/(controlled_stop/control_path|output_dir|run_identity)'],
    'registration_s20261006_nas.json': [r'/attempt_ids'],
    'restart_s20261006_nas.json': [r'/attempt_id', r'/evidence/.*'],
}


def check_documents(host, k, fac):
    """Attempt k+1 package documents against attempt k's: only the changes the manual check (CHECK_PREPARED12) saw."""
    old_pkg = '%s/evo_nas_cuda_recovery%d' % (ROOT, k)
    new_pkg = '%s/evo_nas_cuda_recovery%d' % (ROOT, k + 1)
    failed_root = '%s/runs/%s' % (ROOT, ident(k))
    old, new, problems = {}, {}, []
    for name in DOCS:
        old[name] = jread(host, old_pkg + '/' + name)
        new[name] = jread(host, new_pkg + '/' + name)
        for kind, path in doc_diff(old[name], new[name]):
            if kind != 'changed' or not any(re.fullmatch(p, path) for p in ALLOWED[name]):
                problems.append([name, kind, path])
    s_old, s_new = old['MTR_WOMD_S20261006_NAS.json'], new['MTR_WOMD_S20261006_NAS.json']
    po, pn = s_old['fields']['parent_roots']['value'], s_new['fields']['parent_roots']['value']
    want = {'root_id': ident(k), 'path': failed_root, 'lineage_sha256': fsha(host, failed_root + '/RUN_LINEAGE.jsonl')}
    if pn != po + [want]:
        problems.append(['parent_roots', 'not old + failed root', len(po), len(pn)])
    vo, vn = s_old['fields']['verification_roots']['value'], s_new['fields']['verification_roots']['value']
    vpath = failed_root + '/verification_records.jsonl'
    vwant = vo + [{'path': vpath, 'sha256': fsha(host, vpath)}] if host.p(vpath).is_file() else vo
    if vn != vwant:
        problems.append(['verification_roots', 'not old + failed root record', len(vo), len(vn)])
    f = s_new['fields']
    if f['run_identity']['value'] != ident(k + 1) or f['output_dir']['value'] != '%s/runs/%s' % (ROOT, ident(k + 1)):
        problems.append(['run_identity/output_dir', f['run_identity']['value'], f['output_dir']['value']])
    reg_o, reg_n = old['registration_s20261006_nas.json'], new['registration_s20261006_nas.json']
    if reg_n['attempt_ids'] != reg_o['attempt_ids'] + [ident(k + 1)]:
        problems.append(['registration', 'attempt_ids not old + new attempt'])
    r_o, r_n = old['restart_s20261006_nas.json'], new['restart_s20261006_nas.json']
    for key in ('identity', 'basis', 'replica_migration', 'training_curve_used'):
        if r_o.get(key) != r_n.get(key):
            problems.append(['restart', key])
    ev = r_n.get('evidence', {})
    if (r_n.get('attempt_id'), ev.get('completed_epoch'), ev.get('checkpoint_sha256'), ev.get('failed_attempt')) != \
            (ident(k + 1), fac['completed_epochs'], fac['checkpoint_sha256'], ident(k)):
        problems.append(['restart', 'evidence values'])
    receipt = new['TARGET_NAS_PARSE_RECEIPT.json']
    if [r.get('seed') for r in receipt] != [20261006, 20261007, 20261008]:
        problems.append(['receipt', 'seed order'])
    else:
        res = receipt[0].get('resume', {})
        want_res = {'root_id': ident(k), 'run_id': fac['run_id'], 'checkpoint': fac['checkpoint_path'],
                    'sha256': fac['checkpoint_sha256'], 'epoch': fac['completed_epochs'], 'global_step': fac['global_step']}
        if res != want_res or receipt[0].get('binding_config_sha256') != BINDING or receipt[0].get('mode') != 'resume':
            problems.append(['receipt', 'resume origin or binding'])
        for row, seed in zip(receipt, (20261006, 20261007, 20261008)):
            path = '%s/MTR_WOMD_S%d_NAS.json' % (new_pkg, seed)
            if row['config']['path'] != path or row['config']['sha256'] != fsha(host, path):
                problems.append(['receipt', 'config binding', seed])
    if problems:
        raise Stop('document_check_failed', problems=problems[:40])
    return {'documents': dict((name, fsha(host, new_pkg + '/' + name)) for name in DOCS), 'problems': []}


# ------------------------------------------------------------------------------------- supervisor state


class Supervisor(object):
    def __init__(self, host, state):
        self.host = host
        self.state = Path(state)
        self.init = json.loads((self.state / 'INIT.json').read_bytes())

    # ---- small state helpers
    def heartbeat(self, phase, **extra):
        value = {'observed_utc': utc(), 'phase': phase, 'pid': os.getpid()}
        value.update(extra)
        replace_json(self.state / 'heartbeat.json', value)

    def log(self, event, **extra):
        value = {'observed_utc': utc(), 'event': event}
        value.update(extra)
        append_log(self.state, value)

    def stop_requested(self):
        return (self.state / 'STOP').exists()

    def templates_for(self, k):
        names = template_names(k)
        d = self.state / 'attempts' / ('a%04d' % k)
        out = {}
        for kind in TEMPLATE_KINDS:
            raw = (d / names[kind]).read_bytes()
            want = self.bound_templates[kind]
            if sha_bytes(raw) != want:
                raise Stop('template_digest_differs', kind=kind, attempt=k, observed=sha_bytes(raw), bound=want)
            out[kind] = raw.decode('utf-8')
        return out

    # ---- main loop
    def acquire_lock(self):
        # One deployment = one supervisor run: a second start in the same state directory is refused here, before
        # anything else is written (the lock is never removed; a later deployment uses a new state directory).
        write_json_new(self.state / 'lock.json', dict(self.host.identity(os.getpid()), observed_utc=utc()))

    def run(self):
        current = self.init['current']
        prev = self.init['previous_failure']
        self.bound_templates = dict(self.init['templates'])
        reference = self.init['reference_changed_lines']
        resumes = 0
        k = current['attempt']
        self.log('supervisor_start', attempt=k, init_sha256=sha_bytes((self.state / 'INIT.json').read_bytes()))
        while True:
            if self.stop_requested():
                raise Stop('operator_stop')
            self.heartbeat('watching', attempt=k, auto_resumes_done=resumes)
            work = '%s/fr%d' % (ROOT, k)
            serial = jread(self.host, work + '/serial_launch.json')
            exit_path = work + '/serial_exit.json'
            if not self.host.p(exit_path).exists():
                if self.host.alive(serial):
                    self.host.sleep(POLL_S)
                    continue
                self.host.sleep(EXIT_SETTLE_S)
                if not self.host.p(exit_path).exists():
                    raise Stop('driver_gone_without_serial_exit', attempt=k, driver=serial.get('pid'))
            serial_exit = jread(self.host, exit_path)
            self.wait_processes_gone(k, serial)
            if serial_exit.get('exit_code') == 0:
                raise Stop('completed', attempt=k, serial_exit=serial_exit)
            if serial_exit.get('error') != PRESERVE:
                raise Stop('serial_exit_outside_scope', attempt=k, serial_exit=serial_exit)
            if resumes >= MAX_AUTO_RESUMES:
                raise Stop('auto_resume_budget_exhausted', attempt=k, auto_resumes_done=resumes)
            self.log('failure_seen', attempt=k, serial_exit=serial_exit)
            fac = gather_failure(self.host, k, prev, current)
            self.log('failure_facts', attempt=k, completed_epochs=fac['completed_epochs'], global_step=fac['global_step'],
                     checkpoint_sha256=fac['checkpoint_sha256'], last_step=fac['last_step'])
            current = self.resume(k, prev, fac, current, reference)
            resumes += 1
            prev, k = fac, k + 1

    def wait_processes_gone(self, k, serial):
        child_path = '%s/fr%d/s20261006/launch.json' % (ROOT, k)
        records = [serial]
        if self.host.p(child_path).exists():
            records.append(jread(self.host, child_path))
        start = self.host.now()
        while any(self.host.alive(r) for r in records):
            if self.host.now() - start > EXIT_SETTLE_S:
                raise Stop('processes_alive_after_serial_exit', attempt=k, pids=[r['pid'] for r in records if self.host.alive(r)])
            self.host.sleep(10)

    def resume(self, k, prev, fac, cur, reference):
        n = k + 1
        out_dir = self.state / 'attempts' / ('a%04d' % n)
        for logical in ('%s/evo_nas_cuda_recovery%d' % (ROOT, n), '%s/nas_cuda_recovery%d' % (ROOT, n),
                        '%s/fr%d' % (ROOT, n), '%s/runs/%s' % (ROOT, ident(n))):
            if self.host.p(logical).exists():
                raise Stop('next_attempt_root_exists', path=logical)
        templates = self.templates_for(k)
        first = render_first(k, prev, fac, cur, templates, reference)
        out_dir.mkdir(mode=0o700)
        names = template_names(n)
        for kind in ('prepare', 'driver', 'stage', 'read_current'):
            write_new(out_dir / names[kind], first[kind].encode())
        write_new(out_dir / 'PREPARE_DIFF.txt', ''.join(difflib.unified_diff(
            templates['prepare'].splitlines(True), first['prepare'].splitlines(True),
            fromfile=template_names(k)['prepare'], tofile=names['prepare'])).encode())
        free = self.host.disk_free()
        if free <= MIN_FREE_BYTES:
            raise Stop('disk_free_below_50GiB', free_bytes=free)
        card = self.wait_gpu(n)
        if self.stop_requested():
            raise Stop('operator_stop')
        watched = ['%s/%s' % (ROOT, x) for x in ('evo_nas_cuda_recovery%d/entry_evo/train_entry.py' % k,
                                                 'evo_nas_cuda_recovery%d/entry_evo/train_entry.py' % n,
                                                 'nas_cuda_recovery%d/run_three_seeds_nas.py' % k,
                                                 'nas_cuda_recovery%d/run_three_seeds_nas.py' % n)]
        live = self.host.task_processes(watched)
        if live:
            raise Stop('task_process_alive_before_stage', pids=live)
        self.heartbeat('stage', attempt=n)
        self.log('stage_start', attempt=n, card=card, disk_free_bytes=free)
        rc = self.host.run_bash(out_dir / names['stage'], out_dir / 'stage_stdout.txt', out_dir / 'stage_stderr.txt', STAGE_TIMEOUT_S)
        stage_out = (out_dir / 'stage_stdout.txt').read_bytes().decode('utf-8', 'replace')
        if rc != 0 or ('CL829_PREP%d_END' % n) not in stage_out:
            raise Stop('stage_failed', attempt=n, rc=rc)
        found = [l.split(' ', 1)[1].strip() for l in stage_out.splitlines() if l.startswith('CL829_CUDA_RESUME_RECEIPT_SHA ')]
        new_pkg = '%s/evo_nas_cuda_recovery%d' % (ROOT, n)
        new_receipt = fsha(self.host, new_pkg + '/TARGET_NAS_PARSE_RECEIPT.json')
        if found != [new_receipt]:
            raise Stop('stage_receipt_line_differs', printed=found, on_disk=new_receipt)
        new_driver = fsha(self.host, '%s/nas_cuda_recovery%d/run_three_seeds_nas.py' % (ROOT, n))
        if new_driver != sha_bytes(first['driver'].encode()):
            raise Stop('staged_driver_differs', on_disk=new_driver)
        if fsha(self.host, '%s/nas_cuda_recovery%d/prepare_resume%d.py' % (ROOT, n, n)) != sha_bytes(first['prepare'].encode()):
            raise Stop('staged_prepare_differs')
        docs = check_documents(self.host, k, fac)
        new_config = fsha(self.host, new_pkg + '/MTR_WOMD_S20261006_NAS.json')
        second = render_second(k, prev, fac, cur, templates, reference, new_receipt, new_driver, new_config)
        write_new(out_dir / names['launch'], second['launch'].encode())
        write_new(out_dir / names['verify'], second['verify'].encode())
        write_new(out_dir / ('launch_verify%d.sh' % n), second['launch_verify'].encode())
        if self.stop_requested():
            raise Stop('operator_stop_after_stage', attempt=n)
        self.heartbeat('launch', attempt=n)
        self.log('launch_start', attempt=n, receipt_sha256=new_receipt, driver_sha256=new_driver, config_sha256=new_config)
        rc = self.host.run_bash(out_dir / ('launch_verify%d.sh' % n), out_dir / 'launch_stdout.txt',
                                out_dir / 'launch_stderr.txt', LAUNCH_TIMEOUT_S)
        launch_out = (out_dir / 'launch_stdout.txt').read_bytes().decode('utf-8', 'replace')
        tags = {}
        for line in launch_out.splitlines():
            for tag in ('CL829_CUDA_SUBMITTED', 'CL829_CUDA_READBACK'):
                if line.startswith(tag + ' '):
                    tags.setdefault(tag, []).append(line.split(' ', 1)[1])
        if len(tags.get('CL829_CUDA_SUBMITTED', [])) != 1:
            # Nothing was submitted (or the output is not the manual script's): no new training exists to record.
            raise Stop('launch_not_submitted', attempt=n, rc=rc, tags=dict((t, len(v)) for t, v in tags.items()))
        submitted = json.loads(tags['CL829_CUDA_SUBMITTED'][0])
        readback = json.loads(tags['CL829_CUDA_READBACK'][0]) if len(tags.get('CL829_CUDA_READBACK', [])) == 1 else None
        # From here a new finite driver exists: record it and point at it before judging the readback.
        problems = []
        if rc != 0 or ('CL829_VERIFY%d_END' % n) not in launch_out or readback is None:
            problems.append({'check': 'launch_verify_script', 'rc': rc, 'tags': dict((t, len(v)) for t, v in tags.items())})
        if (submitted.get('parse_receipt_sha256'), submitted.get('script_sha256')) != (new_receipt, new_driver):
            problems.append({'check': 'submitted_binding', 'observed': [submitted.get('parse_receipt_sha256'), submitted.get('script_sha256')]})
        first_step = (readback or {}).get('first_step') or {}
        launch = (readback or {}).get('launch') or {}
        kinds = [e.get('kind') for e in (readback or {}).get('recovery_events', [])]
        if readback is not None:
            if first_step.get('epoch') != fac['completed_epochs'] + 1 or first_step.get('global_step') != fac['global_step']:
                problems.append({'check': 'first_step', 'observed': first_step})
            if launch.get('config_sha256') != new_config:
                problems.append({'check': 'child_config', 'observed': launch.get('config_sha256')})
            if (readback.get('serial_launch') or {}).get('pid') != submitted.get('pid'):
                problems.append({'check': 'serial_pid', 'observed': (readback.get('serial_launch') or {}).get('pid')})
            if 'parent_chain_verified' not in kinds or 'rng_restored' not in kinds:
                problems.append({'check': 'recovery_events', 'observed': kinds})
            if any((readback.get('later_seeds_launched') or {}).values()):
                problems.append({'check': 'later_seeds_launched', 'observed': readback.get('later_seeds_launched')})
        new_cur = {'attempt': n, 'config_sha256': new_config, 'receipt_sha256': new_receipt, 'driver_sha256': new_driver,
                   'ordinal_index': cur['ordinal_index'] + 1}
        files = dict((name, sha_bytes((out_dir / name).read_bytes())) for name in sorted(os.listdir(str(out_dir))))
        record = {'observed_utc': utc(), 'attempt': ident(n), 'resumed_from': fac, 'previous_failure': prev,
                  'binding': new_cur, 'files': files, 'documents': docs['documents'], 'card_at_admission': card,
                  'submitted': submitted, 'verification': 'PASS' if not problems else 'FAILED', 'problems': problems,
                  'readback': None if readback is None else
                  {'observed_utc': readback.get('observed_utc'), 'launch': launch, 'first_step': first_step,
                   'last_step': readback.get('last_step'), 'serial_launch': readback.get('serial_launch'),
                   'recovery_event_kinds': kinds, 'later_seeds_launched': readback.get('later_seeds_launched')}}
        records = self.state / 'records'
        write_json_new(records / ('RESUME_a%04d.json' % n), record)
        self.update_pointer(n, fac, launch, submitted, readback or {}, new_cur,
                            'running_after_automatic_resume' if not problems else 'launched_verification_failed_supervisor_stopped')
        self.log('resumed' if not problems else 'launched_verification_failed', attempt=n, child_pid=launch.get('pid'),
                 driver_pid=submitted.get('pid'), first_step=first_step, record='records/RESUME_a%04d.json' % n)
        if problems:
            raise Stop('launch_verification_failed', attempt=n, problems=problems)
        self.bound_templates = dict((kind, files[template_names(n)[kind]]) for kind in TEMPLATE_KINDS)
        return new_cur

    def wait_gpu(self, n):
        start = self.host.now()
        while True:
            card = self.host.card()
            if card[:2] != [GPU, BUS]:
                raise Stop('gpu_identity_differs', card=card)
            if int(card[3]) >= ADMIT_MIB:
                return card
            if self.host.now() - start > GPU_WAIT_MAX_S:
                raise Stop('gpu1_not_admissible', card=card, waited_s=int(self.host.now() - start))
            if self.stop_requested():
                raise Stop('operator_stop')
            self.heartbeat('waiting_for_gpu1', attempt=n, card=card)
            self.host.sleep(GPU_POLL_S)

    def update_pointer(self, n, fac, launch, submitted, readback, new_cur, status):
        path = self.state / 'CURRENT.json'
        old = json.loads(path.read_bytes()) if path.exists() else self.init['pointer']
        value = dict(old)
        checkpoint = dict(fac['lineage_row'])
        checkpoint['nas_archive'] = fac['nas_archive']
        value.update({
            'active_attempt': ident(n), 'active_training_pid': launch.get('pid'),
            'active_training_start_ticks': launch.get('start_ticks'), 'server_serial_pid': submitted.get('pid'),
            'server_package_root': '%s/evo_nas_cuda_recovery%d' % (ROOT, n), 'server_control_root': '%s/nas_cuda_recovery%d' % (ROOT, n),
            'server_work_root': '%s/fr%d' % (ROOT, n), 'parse_receipt_sha256': new_cur['receipt_sha256'],
            'driver_sha256': new_cur['driver_sha256'], 'config_sha256': new_cur['config_sha256'],
            'last_complete_checkpoint': checkpoint, 'last_complete_epoch': fac['completed_epochs'],
            'last_failure': {'attempt': ident(fac['attempt']), 'exit_code': fac['child_exit'].get('exit_code'),
                             'observed_utc': fac['child_exit'].get('observed_utc'), 'last_step': fac['last_step']},
            'historical_attempts_preserved': old.get('historical_attempts_preserved', []) + ['a%04d' % fac['attempt']],
            'nas_archive_epochs_observed': sorted(set(old.get('nas_archive_epochs_observed', []) + fac['nas_archive_epochs'])),
            'observed_utc': readback.get('observed_utc'), 'verified_last_step': readback.get('last_step'),
            'status': status, 'resume_record': str(self.state / 'records' / ('RESUME_a%04d.json' % n)),
            'pointer_updated_utc': utc()})
        replace_json(path, value)


def dryrun(host, init, templates, expected):
    """Read-only replay of one transition that already happened by hand (k -> k+1) on the server.

    Runs the supervisor's own fact gathering, rendering and document check on the real files of that transition and
    compares the rendered files with the ones the manual resume actually used. Writes nothing, launches nothing."""
    k = init['current']['attempt']
    n = k + 1
    prev, cur, reference = init['previous_failure'], init['current'], init['reference_changed_lines']
    report = {'python': sys.version.split()[0], 'attempt': k}
    work = '%s/fr%d' % (ROOT, k)
    serial = jread(host, work + '/serial_launch.json')
    serial_exit = jread(host, work + '/serial_exit.json')
    child = jread(host, work + '/s20261006/launch.json')
    report['serial_exit_is_seed06_preserve'] = serial_exit.get('error') == PRESERVE
    report['driver_and_child_gone'] = (not host.alive(serial)) and (not host.alive(child))
    fac = gather_failure(host, k, prev, cur)
    report['facts'] = dict((key, fac[key]) for key in ('run_id', 'completed_epochs', 'global_step', 'checkpoint_sha256',
                                                        'config_sha256', 'receipt_sha256', 'driver_sha256', 'last_step',
                                                        'nas_archive_epochs'))
    first = render_first(k, prev, fac, cur, templates, reference)
    on_server = {'prepare': fsha(host, '%s/nas_cuda_recovery%d/prepare_resume%d.py' % (ROOT, n, n)),
                 'driver': fsha(host, '%s/nas_cuda_recovery%d/run_three_seeds_nas.py' % (ROOT, n))}
    report['rendered_sha256'] = dict((kind, sha_bytes(first[kind].encode())) for kind in first)
    report['prepare_equals_server_copy'] = report['rendered_sha256']['prepare'] == on_server['prepare'] == expected['prepare']
    report['driver_equals_server_copy'] = report['rendered_sha256']['driver'] == on_server['driver'] == expected['driver']
    report['read_current_equals_manual'] = report['rendered_sha256']['read_current'] == expected['read_current']
    report['stage_equals_manual'] = report['rendered_sha256']['stage'] == expected['stage']
    if not report['stage_equals_manual'] and 'stage_text' in expected:
        report['stage_diff'] = [l for l in difflib.unified_diff(expected['stage_text'].split('\n'), first['stage'].split('\n'),
                                                                 lineterm='', n=0)][:12]
    docs = check_documents(host, k, fac)
    report['document_check'] = 'PASS'
    new_pkg = '%s/evo_nas_cuda_recovery%d' % (ROOT, n)
    new_receipt = fsha(host, new_pkg + '/TARGET_NAS_PARSE_RECEIPT.json')
    new_config = fsha(host, new_pkg + '/MTR_WOMD_S20261006_NAS.json')
    second = render_second(k, prev, fac, cur, templates, reference, new_receipt, on_server['driver'], new_config)
    for kind in ('launch', 'verify', 'launch_verify'):
        report['rendered_sha256'][kind] = sha_bytes(second[kind].encode())
        report[kind + '_equals_manual'] = report['rendered_sha256'][kind] == expected[kind]
    report['new_documents_sha256'] = docs['documents']
    later = '%s/fr%d' % (ROOT, n)
    report['running_attempt'] = {'attempt': n, 'driver_alive': host.alive(jread(host, later + '/serial_launch.json')),
                                 'serial_exit_present': host.p(later + '/serial_exit.json').exists()}
    return report


def main(argv, host=None):
    # host is given only by the local rehearsal (a stand-in tree); deployment calls main(sys.argv).
    if len(argv) != 3 or argv[1] != 'run':
        raise SystemExit('usage: auto_resume_s06.py run STATE_DIR')
    supervisor = Supervisor(host if host is not None else Host(), argv[2])
    try:
        supervisor.acquire_lock()
    except FileExistsError:
        raise SystemExit('lock.json exists in this state directory; refusing to start a second supervisor run')
    try:
        supervisor.run()
    except Stop as stop:
        record = {'observed_utc': utc(), 'reason': stop.reason, 'details': stop.details}
    except Exception as exc:  # anything unexpected also ends the supervisor; training is not touched
        record = {'observed_utc': utc(), 'reason': 'supervisor_error', 'details': {'error': repr(exc), 'traceback': traceback.format_exc()}}
    write_json_new(supervisor.state / 'STOPPED.json', record)
    supervisor.log('supervisor_stopped', reason=record['reason'])
    replace_json(supervisor.state / 'heartbeat.json', {'observed_utc': utc(), 'phase': 'stopped', 'reason': record['reason'], 'pid': os.getpid()})
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
