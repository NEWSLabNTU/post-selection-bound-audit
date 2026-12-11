# CL992-S3 phase B: build a 142 launch script (sent by ssh142.py --script) that starts a job detached under
# /tmp3/thsxw_wf/womd_v1/logs/jobs/<name>/ and returns.  After the pattern of make_deploy_142_r4a.py: the job script and
# any input files travel as base64 lines that bash's builtin printf pipes into base64 -d; each is checked with
# sha256sum -c - against the digest computed here; no here-document (the builder refuses '<<').
# The launch script: clock; the gate reader (a CL807 cpu-shard -> GATE_HOLD, exit 9, nothing written); nvidia-smi -L,
# df, free, load; the job folder must not exist (exit 6); write job.sh and the inputs; start
# `setsid nohup env [VARS] bash job.sh JOB_DIR` with stdout/stderr to JOB_DIR/stdout.txt; write pid.txt and launch.json;
# after 5 s print the process and the first lines of stdout.txt.
# usage: python -I -B make_job_launch_142.py JOB_SCRIPT NAME OUT [--input NAME=PC_PATH ...] [--env K=V ...]
import argparse, base64, hashlib, re, sys
from pathlib import Path

W = '/tmp3/thsxw_wf/womd_v1'
PY = '/home/thsxw/cl464/venv310/bin/python'


def q(s):
    assert "'" not in s and '\n' not in s, s
    return "'" + s + "'"


def b64_lines(data):
    t = base64.b64encode(data).decode('ascii')
    return [t[i:i + 76] for i in range(0, len(t), 76)] or ['']


def put(data, dest):
    lines = b64_lines(data)
    out = ["printf '%s\\n' \\"] + ['%s \\' % q(x) for x in lines[:-1]] + ['%s | base64 -d > %s' % (q(lines[-1]), dest)]
    out.append("printf '%%s  %%s\\n' %s %s | sha256sum -c - || { echo 'STOP digest of %s'; exit 5; }" % (hashlib.sha256(data).hexdigest(), dest, dest))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('job'); ap.add_argument('name'); ap.add_argument('out')
    ap.add_argument('--input', action='append', default=[]); ap.add_argument('--env', action='append', default=[])
    a = ap.parse_args()
    assert re.fullmatch(r'[a-z0-9_]+', a.name), a.name
    job = Path(a.job).read_bytes()
    J = '%s/logs/jobs/%s' % (W, a.name)
    for e in a.env:
        assert re.fullmatch(r'[A-Z0-9_]+=[A-Za-z0-9_./-]*', e), e
    L = ['set -u', 'export LC_ALL=C', 'W=%s; J=%s; PY=%s' % (W, J, PY),
         'echo "CLOCK $(date \'+%F %T %z\') epoch $(date +%s.%N)"',
         'G=$($PY -I -B $W/code/s3_throttle_r3.py gate 2>&1); echo "$G"',
         'case "$G" in *\'"running": false\'*) ;; *\'"running": true\'*) echo GATE_HOLD; exit 9;; *) echo GATE_ERROR; exit 10;; esac',
         'nvidia-smi -L; df -B1 /tmp3; free -b; cat /proc/loadavg',
         'test ! -e $J || { echo "STOP $J exists"; exit 6; }',
         'mkdir -p $J']
    L += put(job, '$J/job.sh')
    inputs = []
    for spec in a.input:
        name, src = spec.split('=', 1)
        assert re.fullmatch(r'[A-Za-z0-9_.-]+', name), name
        data = Path(src).read_bytes()
        L += put(data, '$J/' + name)
        inputs.append((name, hashlib.sha256(data).hexdigest()))
    env = ' '.join(a.env)
    L += ['cd $J',
          'setsid nohup env %s bash $J/job.sh $J > $J/stdout.txt 2>&1 < /dev/null &' % env,
          'echo $! > $J/pid.txt',
          'printf \'{"name":"%s","pid":%%s,"launched_at":"%%s","job_sha256":"%s","env":"%s","inputs":"%s"}\\n\' "$(cat $J/pid.txt)" "$(date -Iseconds)" > $J/launch.json'
          % (a.name, hashlib.sha256(job).hexdigest(), env, ' '.join('%s:%s' % x for x in inputs)),
          'sleep 5', 'echo "LAUNCHED pid=$(cat $J/pid.txt)"', 'cat $J/launch.json',
          'ps -o pid=,stat=,etimes=,args= -p "$(cat $J/pid.txt)" || echo "PID_GONE"',
          'echo "== stdout.txt (first 20 lines)"; head -n 20 $J/stdout.txt',
          'echo "CLOCK_END $(date \'+%F %T %z\')"']
    text = '\n'.join(L) + '\n'
    assert '<<' not in text, 'here-document'
    Path(a.out).open('x', encoding='utf-8', newline='\n').write(text)
    print('LAUNCH %s job_sha256=%s inputs=%s bytes=%d out_sha256=%s' % (a.name, hashlib.sha256(job).hexdigest(), inputs, len(text.encode()), hashlib.sha256(text.encode()).hexdigest()))


if __name__ == '__main__':
    sys.exit(main())
