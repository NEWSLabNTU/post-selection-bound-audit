"""CL308 host-side admission and training-protection monitor (rulings 2 and 3; spec section 5).  Standard library
only; runs outside the sandbox (it needs read-only status of the training job and nvidia-smi), changes nothing.

  admission.py entry NAME MODE [NEED_BYTES]    stage admission; exit 0 admit, 8 defer, 9 stop
  admission.py monitor NAME                    one monitoring tick while a worker runs; writes work/status/YIELD
Training rule: baseline = mean of epochs 50-52 (34.93 min, read before CL308 started).  The first two complete
epochs that start after the CL308 start T0 must average <= 1.2 x baseline; at every later stage entry the two most
recent complete epochs (started after T0) are rechecked with the same criterion.
"""
import datetime as dt
import glob
import json
import os
import shutil
import subprocess
import sys

T = '/home/thsxw/cl131/cl308_womd_noise_w1'
S = T + '/work/status'
CKPT = '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints'
T0 = dt.datetime(2026, 11, 19, 11, 53, 44, tzinfo=dt.timezone(dt.timedelta(hours=8))).timestamp()
BASELINE_MIN = (37.96 + 32.73 + 34.10) / 3.0
LIMIT_MIN = 1.2 * BASELINE_MIN
FLOOR = 10 ** 12
MIN_FREE_MIB = 8192


def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')


def epochs():
    ck = sorted((int(os.path.basename(p)[6:9]), os.path.getmtime(p)) for p in glob.glob(CKPT + '/epoch=*.ckpt'))
    out = []
    for (e0, t0), (e1, t1) in zip(ck, ck[1:]):
        out.append({'epoch': e1, 'start': t0, 'end': t1, 'minutes': (t1 - t0) / 60.0, 'after_t0': t0 >= T0})
    return out, len(ck)


def training_check(mode):
    ep, n = epochs()
    after = [e for e in ep if e['after_t0']]
    rec = {'baseline_min': round(BASELINE_MIN, 3), 'limit_min': round(LIMIT_MIN, 3), 'checkpoints': n,
           'epochs_after_t0': [(e['epoch'], round(e['minutes'], 2)) for e in after],
           'terminal': os.path.exists('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/job/terminal.json')}
    ok = True
    if len(after) >= 2:
        first = (after[0]['minutes'] + after[1]['minutes']) / 2
        rec['first_two_mean_min'] = round(first, 3)
        ok = first <= LIMIT_MIN
        if mode == 'entry':
            last = (after[-1]['minutes'] + after[-2]['minutes']) / 2
            rec['latest_two_mean_min'] = round(last, 3)
            ok = ok and last <= LIMIT_MIN
    else:
        rec['note'] = 'fewer than two complete epochs since T0; criterion not yet decidable'
    # ruling 2026-11-20 00:25 item 3: a normal end of training (terminal.json present with state completed_finished
    # and PID 588710 gone) passes the training criterion.
    if rec['terminal'] and not os.path.exists('/proc/588710'):
        try:
            with open('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/job/terminal.json', encoding='utf-8') as f:
                rec['terminal_state'] = json.load(f).get('state')
        except (OSError, ValueError):
            rec['terminal_state'] = None
        if rec['terminal_state'] == 'completed_finished':
            rec['training_ended_normally'] = True
            ok = True
    rec['ok'] = ok
    return rec


def gpu_check(uuid):
    q = subprocess.check_output(['nvidia-smi', '--query-gpu=index,uuid,memory.free,memory.used,utilization.gpu',
                                 '--format=csv,noheader,nounits'], text=True)
    apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory',
                                    '--format=csv,noheader,nounits'], text=True)
    card = None
    for line in q.splitlines():
        idx, u, free, used, util = [x.strip() for x in line.split(',')]
        if u == uuid:
            card = {'index': int(idx), 'uuid': u, 'free_mib': int(free), 'used_mib': int(used), 'util': util}
    if card is None:
        return {'ok': False, 'reason': 'card not found'}
    co = []
    for line in apps.splitlines():
        u, pid, mib = [x.strip() for x in line.split(',')]
        if u != uuid:
            continue
        try:
            args = open('/proc/%s/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode(errors='replace')
            user = subprocess.check_output(['ps', '-o', 'user=', '-p', pid], text=True).strip()
        except (OSError, subprocess.CalledProcessError):
            args, user = '', '?'
        co.append({'pid': int(pid), 'mib': int(mib), 'user': user, 'training': 'train_entry.py' in args and 'womd' in args,
                   'cl286': 'cl286' in args, 'cl308': 'cl308' in args, 'cmd': args[:160]})
    card['co_residents'] = co
    reasons = []
    if card['free_mib'] < MIN_FREE_MIB:
        reasons.append('free %d MiB < %d' % (card['free_mib'], MIN_FREE_MIB))
    if any(c['training'] for c in co):
        reasons.append('WOMD training on this card')
    if any(c['cl286'] for c in co):
        reasons.append('CL286B on this card')
    if any(c['cl308'] for c in co):
        reasons.append('another CL308 process on this card')
    card['ok'] = not reasons
    card['reasons'] = reasons
    return card


def main():
    kind, name = sys.argv[1], sys.argv[2]
    rec = {'time': now(), 'kind': kind, 'stage': name}
    if kind == 'entry':
        mode = sys.argv[3]
        need = int(sys.argv[4]) if len(sys.argv) > 4 else 0
        free = shutil.disk_usage('/home').free
        rec['home_free'] = free
        rec['need_bytes'] = need
        rec['disk_ok'] = free - need >= FLOOR
        rec['training'] = training_check('entry')
        rec['load'] = open('/proc/loadavg').read().split()[:3]
        if mode.startswith('gpu:'):
            rec['gpu'] = gpu_check(mode[4:])
        verdict = 0
        if not rec['disk_ok'] or not rec['training']['ok']:
            verdict = 9
        elif 'gpu' in rec and not rec['gpu']['ok']:
            verdict = 8
        rec['verdict'] = {0: 'admit', 8: 'defer', 9: 'stop'}[verdict]
        print(json.dumps(rec, sort_keys=True), flush=True)
        return verdict
    if kind == 'monitor':
        tr = training_check('monitor')
        free = shutil.disk_usage('/home').free
        reasons = []
        if not tr['ok']:
            reasons.append('training first-two-epoch mean %s min > %.2f' % (tr.get('first_two_mean_min'), LIMIT_MIN))
        if free < FLOOR:
            reasons.append('/home free %d < 1e12' % free)
        if reasons and not os.path.exists(S + '/YIELD'):
            with open(S + '/YIELD', 'w') as f:
                f.write('%s %s\n' % (now(), '; '.join(reasons)))
        rec.update(training=tr, home_free=free, reasons=reasons)
        print(json.dumps(rec, sort_keys=True), flush=True)
        return 0
    return 2


if __name__ == '__main__':
    sys.exit(main())
