nvidia-smi
# supplement CL1069: write run of tools/b1_marker.py (bytes embedded below)
date -Is
df -T /tmp3 | tail -n 1
/usr/bin/python3 -I -S -B - --mode real --write <<'B1_MARKER_PY'
"""Hand-written b1 marker on 142 (supplement CL1069 section 2).  Without --write it only reads and prints the decision.
It writes one file, launch_b1/CHAIN_DONE.json, and only when b1 will not complete any more and GPU0 is free.
Sends no signal, starts nothing, touches no other file.
real:      /usr/bin/python3 -I -S -B b1_marker.py --mode real [--write]
rehearsal: python -I -B b1_marker.py --mode rehearsal --base DIR [--write]   (all paths and probes are files under DIR)
Exit: 0 decision printed (or marker written), 3 refused / nothing to do with --write."""
import argparse
import datetime as dt
import glob
import json
import os
import subprocess
import sys
import time

T = '/tmp3/thsxw_mtr_formal/throughput06_20261206'
GPU0 = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
BUSY = ('mig_cert', 'entry_tp', 'compare_mig', 'launch_b1/chain.sh', 'launch_mig_b1')
WAITER = 'waiter_mig_b1_r3.py'


def paths(base):
    if base is None:
        return dict(wf='/tmp3/thsxw_wf/womd_v1/train/womd-s20261007-v1*/runs/*/run_end_record.json', launch=T + '/launch_b1',
                    wait=T + '/waiter_mig_b1_r3/state', chain='/tmp3/thsxw_mtr_formal/mtr0708_chain/state_08/chain.log')
    return dict(wf=base + '/wf/*/runs/*/run_end_record.json', launch=base + '/launch_b1', wait=base + '/wait', chain=base + '/chain.log')


def wf_finished(pattern):  # the chain's own rule: finished, 150 of 150, read checks skipped
    for p in sorted(glob.glob(pattern)):
        if '-readcheck/' in p.replace('\\', '/'):
            continue
        try:
            r = json.load(open(p))
        except (OSError, ValueError):
            continue
        if r.get('terminal_state') == 'finished' and r.get('target_epochs') == 150 and r.get('completed_epochs') == 150:
            return p
    return None


def commands(base):
    if base is not None:
        return open(base + '/procs', encoding='utf-8').read().splitlines()
    out = []
    for d in os.listdir('/proc'):
        if d.isdigit() and int(d) != os.getpid():
            try:
                c = open('/proc/%s/cmdline' % d, 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace').strip()
            except OSError:
                continue
            if c:
                out.append(d + ' ' + c)
    return out


def gpu_apps(base):
    """(ok, text): ok only when the query itself succeeded."""
    if base is not None:
        t = open(base + '/gpu_apps', encoding='utf-8').read().strip()
        return t != 'QUERY_FAILS', t
    try:
        r = subprocess.run(['nvidia-smi', '-i', GPU0, '--query-compute-apps=pid', '--format=csv,noheader'], stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, timeout=60)
    except Exception as e:
        return False, repr(e)
    return r.returncode == 0, r.stdout.strip()


def decide(p, base):
    s = {'wf07_end_record': wf_finished(p['wf']), 'done_exists': os.path.lexists(p['launch'] + '/CHAIN_DONE.json'),
         'launch_dir': os.path.isdir(p['launch']), 'b1_started': os.path.isfile(p['launch'] + '/t_start_unix'),
         'called_marker': os.path.exists(p['wait'] + '/called')}
    rows = []
    for x in open(p['wait'] + '/waiter.log', encoding='utf-8'):
        if x.strip():
            rows.append(json.loads(x))
    fin = [r for r in rows if r.get('event') == 'FINAL']
    s['waiter_final'] = {k: fin[-1].get(k) for k in ('t', 'outcome', 'launch_rc', 'note')} if fin else None
    cmds = commands(base)
    s['waiter_alive'] = [c[:160] for c in cmds if WAITER in c]
    s['b1_processes'] = [c[:160] for c in cmds if any(b in c for b in BUSY)]
    ok, apps = gpu_apps(base)
    s['gpu0_query_ok'], s['gpu0_apps'] = ok, apps
    called_ok = bool(fin) and fin[-1].get('outcome') == 'CALLED' and fin[-1].get('launch_rc') == 0
    if s['done_exists']:
        return 'D', 'CHAIN_DONE.json exists: nothing to do', s
    if s['wf07_end_record'] is None:
        return 'REFUSE', 'no finished 150 of 150 end record of Wayformer WOMD 07', s
    if s['b1_processes']:
        return 'D', 'b1 is running', s
    if not ok:
        return 'REFUSE', 'the GPU0 query failed', s
    if apps:
        return 'REFUSE', 'GPU0 has a compute process', s
    if fin and not called_ok:
        return 'A', 'the b1 waiter ended without a successful launch (%s, rc %s)' % (fin[-1].get('outcome'), fin[-1].get('launch_rc')), s
    if called_ok:
        return 'C', 'b1 was launched and died before writing CHAIN_DONE.json', s
    if s['waiter_alive']:
        return 'D', 'the b1 waiter is still waiting', s
    if s['b1_started']:
        return 'C', 'b1 was launched, its waiter and its processes are gone, no CHAIN_DONE.json', s
    if not s['called_marker'] and not s['launch_dir']:
        return 'B', 'the b1 waiter is gone without a final record and never called the launch script', s
    return 'REFUSE', 'a state the supplement does not describe: report it', s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=('real', 'rehearsal'), required=True)
    ap.add_argument('--base')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    if (a.mode == 'real') == bool(a.base):
        sys.exit('--base goes with rehearsal only')
    p = paths(a.base)
    now = dt.datetime.now().astimezone().isoformat(timespec='seconds')
    case, why, s = decide(p, a.base)
    print('DECISION ' + json.dumps({'t': now, 'case': case, 'why': why, 'state': s}, sort_keys=True), flush=True)
    if not a.write:
        return 0
    if case not in ('A', 'B', 'C'):
        print('NOT_WRITTEN ' + why)
        return 3
    rc = p['launch'] + '/sup.rc'
    row = {'started': s['b1_started'], 'manual': True, 'supplement': 'CL1069', 'case': case, 'reason': why, 'written_at': now,
           'note': 'written by hand by the MTR nuPlan executor; b1 did NOT complete and has no result from this file',
           'sup_rc': open(rc).read().strip() if os.path.isfile(rc) else None, 'waiter_final': s['waiter_final'], 'gpu0_apps': s['gpu0_apps']}
    os.makedirs(p['launch'], mode=0o700, exist_ok=True)
    done, tmp = p['launch'] + '/CHAIN_DONE.json', p['launch'] + '/CHAIN_DONE.json.cl1069_part'
    with open(tmp, 'x', encoding='utf-8') as f:
        f.write(json.dumps(row, sort_keys=True) + '\n')
        f.flush()
        os.fsync(f.fileno())
    os.link(tmp, done)  # gives the file its final name; fails if the name is taken, so nothing is ever overwritten
    os.unlink(tmp)
    print('MARKER_WRITTEN ' + done + ' ' + open(done, encoding='utf-8').read().strip(), flush=True)
    if a.mode == 'real':
        time.sleep(50)  # the chain polls every 15 s and needs two free polls
        print('CHAIN_LOG ' + ' | '.join(x.strip()[:500] for x in open(p['chain'], encoding='utf-8').readlines()[-3:]), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
B1_MARKER_PY
echo "RC $?"
ls -la /tmp3/thsxw_mtr_formal/throughput06_20261206/launch_b1 2>&1 | head
date -Is
echo B1_MARKER_SCRIPT_DONE
