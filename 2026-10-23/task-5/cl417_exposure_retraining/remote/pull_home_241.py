"""CL417 (user 18:2x: move nothing, rest of the roots to /home): the /home part.  Waits until the evo job (pull_241.py) has ended
(pull.paused_no_room, pull.done or pull.failed), then pulls every root without an ok_ marker into /home, same checks.
Original evo-job description follows.
 pull the formal training roots from 243 into /mnt/evo/thsxw/cl417_exposure/h5_trainorder/<root>/,
in root order, while evo keeps at least 50 GB free after each root (checked right before each root).  The first root that does not fit
stops the evo pulling (the rest waits for the user's answer on what to move).  Each root: rsync (CL116 pull key, read-only on 243),
then SHA-256 of 0.h5 and file_list.pkl against the formal root table.  A mismatch stops the job.  243 is never written."""
import hashlib, json, os, shutil, subprocess, sys, time

ROOTS = json.loads(sys.argv[2])          # [[root_id, artifact_sha256, file_list_sha256, h5_bytes], ...]
CTL = sys.argv[1]
DATA = '/home/thsxw/cl417_exposure/h5_trainorder_home'
SRC = 'thsxw@10.4.42.243:/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/'
SSH = 'ssh -i /home/thsxw/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10'
MARGIN = 150 * 10**9  # the seed-2 floor on /home
LIST_ALLOW = 64 << 20


def log(**kw):
    kw['t'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(CTL + '/pull_home.log', 'a') as f:
        f.write(json.dumps(kw, sort_keys=True) + '\n')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def main():
    while not any(os.path.exists(os.path.join(CTL, n)) for n in ('pull.paused_no_room', 'pull.done', 'pull.failed')):
        time.sleep(30)
    if os.path.exists(os.path.join(CTL, 'pull.failed')):
        log(event='evo_job_failed_not_starting')
        return
    os.makedirs(DATA, exist_ok=True)
    log(event='start', roots=len(ROOTS))
    for rid, art, fl, size in ROOTS:
        dst = os.path.join(DATA, rid)
        if os.path.exists(os.path.join(CTL, 'ok_' + rid)):
            continue
        free = shutil.disk_usage('/home').free
        have = sum(os.path.getsize(os.path.join(dst, n)) for n in os.listdir(dst)) if os.path.isdir(dst) else 0
        if free - (size + LIST_ALLOW - have) < MARGIN:
            log(event='stop_no_room', root=rid, free=free, need=size + LIST_ALLOW - have, margin=MARGIN)
            open(CTL + '/pull_home.paused_no_room', 'w').write(rid + '\n')
            return
        os.makedirs(dst, exist_ok=True)
        for attempt in (1, 2, 3):
            t0 = time.time()
            r = subprocess.run(['rsync', '-a', '--partial', '-e', SSH, SRC + rid + '/0.h5', SRC + rid + '/file_list.pkl', dst + '/'],
                               capture_output=True, text=True, stdin=subprocess.DEVNULL)
            log(event='rsync', root=rid, attempt=attempt, rc=r.returncode, s=round(time.time() - t0), stderr=r.stderr[-800:])
            if r.returncode == 0:
                break
            time.sleep(60)
        else:
            open(CTL + '/pull_home.failed', 'w').write('rsync %s\n' % rid)
            return
        got_h5, got_fl = sha(os.path.join(dst, '0.h5')), sha(os.path.join(dst, 'file_list.pkl'))
        ok = got_h5 == art and got_fl == fl and os.path.getsize(os.path.join(dst, '0.h5')) == size
        log(event='verify', root=rid, h5_sha_ok=got_h5 == art, file_list_sha_ok=got_fl == fl, h5_sha=got_h5, file_list_sha=got_fl, bytes=os.path.getsize(os.path.join(dst, '0.h5')))
        if not ok:
            open(CTL + '/pull_home.failed', 'w').write('sha %s\n' % rid)
            return
        for n in ('0.h5', 'file_list.pkl'):
            os.chmod(os.path.join(dst, n), 0o444)
        open(os.path.join(CTL, 'ok_' + rid), 'w').write(got_h5 + '\n')
    log(event='all_done')
    open(CTL + '/pull_home.done', 'w').write('ok\n')


if __name__ == '__main__':
    main()
