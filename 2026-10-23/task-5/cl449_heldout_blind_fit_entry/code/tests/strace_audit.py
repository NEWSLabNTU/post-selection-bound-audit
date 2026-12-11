"""CL449 dynamic output audit (review finding 9): the actual launch wrapper -> supervisor -> worker on a stand-in success
fixture under strace -f, and the positive real-reader branch on writer-format synthetic files.

usage: python -B tests/strace_audit.py CODE_ROOT WORK_DIR        exit 0 only if both classifications pass
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import standin_data as SD  # noqa: E402
import obs_driver as OD  # noqa: E402

CALLS = ('open,openat,creat,rename,renameat,renameat2,link,linkat,unlink,unlinkat,rmdir,mkdir,mkdirat,chmod,fchmod,'
         'fchmodat,execve,socket,connect,dup2,dup3,close,pipe2,clone,clone3,fork,vfork')


def main(argv):
    code, work = os.path.abspath(argv[1]), os.path.abspath(argv[2])
    os.makedirs(work, exist_ok=True)
    info = SD.make(os.path.join(work, 'data'), seed=11)
    sys.path.insert(0, code)
    from cl449 import codefiles
    _, table = codefiles.manifest(code)
    b = SD.binding(info, OD.SYSTEM, table, OD.runtime(), family='A', label_seed=3, delay=5, maxrt=3600)
    b['publish_period_s'] = 5
    bpath = os.path.join(work, 'binding.json')
    json.dump(b, open(bpath, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    run_root, lid = os.path.join(work, 'run'), 'STRACE-01'
    trace = os.path.join(work, 'strace_entry.txt')
    with open(os.devnull, 'rb') as dn_in, open(os.devnull, 'wb') as dn_out:
        rc = subprocess.call(['strace', '-f', '-qq', '-s', '256', '-e', 'trace=' + CALLS, '-o', trace, 'bash',
                              os.path.join(code, 'launch', 'blindfit_launch.sh'), code, bpath, run_root, lid,
                              str(OD.SYSTEM)], stdin=dn_in, stdout=dn_out, stderr=dn_out, cwd='/')
    rpath = os.path.join(run_root, 'public', lid, 'RECEIPT.json')
    t0 = time.time()
    while not os.path.exists(rpath) and time.time() - t0 < 900:
        time.sleep(1)
    r1 = subprocess.call([sys.executable, '-B', os.path.join(HERE, 'strace_classify.py'), trace, run_root, lid,
                          str(OD.SYSTEM), os.path.join(work, 'STRACE_ENTRY_CLASSIFIED.json')])
    # ---- positive real-reader branch (synthetic writer-format H5, synthetic unlock; no real data)
    rw = os.path.join(work, 'reader')
    subprocess.check_call([sys.executable, '-B', os.path.join(HERE, 'real_reader_harness.py'), 'make', rw])
    rtrace = os.path.join(work, 'strace_reader.txt')
    with open(os.devnull, 'rb') as dn_in, open(os.devnull, 'wb') as dn_out:
        rr = subprocess.call(['strace', '-f', '-qq', '-s', '256', '-e', 'trace=' + CALLS, '-o', rtrace, sys.executable,
                              '-B', os.path.join(HERE, 'real_reader_harness.py'), 'read', rw],
                             stdin=dn_in, stdout=dn_out, stderr=dn_out, cwd='/')
    r2 = subprocess.call([sys.executable, '-B', os.path.join(HERE, 'strace_classify.py'), rtrace, os.path.join(rw, 'norun'),
                          'NONE', str(OD.SYSTEM), os.path.join(work, 'STRACE_READER_CLASSIFIED.json'), '--reader',
                          os.path.join(rw, 'writer.h5'), os.path.join(rw, 'data', 'cache')])
    out = {'wrapper_rc': rc, 'receipt': open(rpath).read() if os.path.exists(rpath) else None,
           'entry_classification_rc': r1, 'reader_rc': rr, 'reader_classification_rc': r2}
    json.dump(out, open(os.path.join(work, 'STRACE_AUDIT.json'), 'w'), indent=1)
    print(json.dumps(out))
    return 0 if (r1 == 0 and r2 == 0 and rr == 0 and out['receipt'] and '"SUCCESS"' in out['receipt']) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
