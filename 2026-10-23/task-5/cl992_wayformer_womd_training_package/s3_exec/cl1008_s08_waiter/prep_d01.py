# CL1008 side B, rehearsal D01 (detachment, row W7d): build one stand-in case under ROOT (new directory) for a
# waiter started in the arm command's form: P1 stand-in WAIT twice then VERIFIED, read check PASS, launch 0, status.
# Prints the manifest path.  usage: python3 -I -S -B prep_d01.py ROOT
import hashlib, json, os, sys

d = sys.argv[1]; os.mkdir(d); os.mkdir(os.path.join(d, 'mtr'))
calls, cnt = os.path.join(d, 'calls.log'), os.path.join(d, 'p1count')
open(os.path.join(d, 'gpu1.txt'), 'x').write('')
body = {'p1': 'n=$(cat %s 2>/dev/null || echo 0); n=$((n+1)); echo $n > %s; if [ $n -lt 3 ]; then echo "WAIT_FINAL_RECEIPT 149"; exit 0; fi; echo "P1_TERMINAL_CKPT_VERIFIED {}"; exit 0' % (cnt, cnt),
        'readcheck': 'echo "READCHECK_CONTENT_PASS 486484"; exit 0', 'launch': 'echo "WOMD08_FORMAL_SUBMITTED_PID 1"; exit 0',
        'status': 'echo "WOMD08_SAME_SEED_MANIFEST_PASS r"; exit 0'}
man = {}
for k, b in body.items():
    p = os.path.join(d, k + '.sh')
    open(p, 'x').write('echo "$(date +%%s.%%N) %s" >> %s\n%s\n' % (k, calls, b))
    man[k] = {'path': p, 'sha256': hashlib.sha256(open(p, 'rb').read()).hexdigest()}
mf = os.path.join(d, 'manifest.json'); json.dump(man, open(mf, 'x'))
print(mf)
