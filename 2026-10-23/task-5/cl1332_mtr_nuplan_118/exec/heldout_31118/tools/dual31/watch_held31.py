"""118 held31: check the 07 -> 08 certificate chain every 10 minutes, resume once."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess as sp
import time

P = Path('/home/thsxw/mtr_eval_118_20261212/prod_r1')
os.chdir(P)
os.umask(0o077)
L = P/'log/held31_gpu1'
J = P/'jobs/held31_gpu1'
names = ('held31_certificate_s07', 'held31_certificate_s08')
sessions = ('mtr_held31_dual78', 'mtr_held31_dual78_once')
chain = P/'tools/dual31/chain_prod_held31.sh'
program = chain.with_name('ledger_4090_held31.py')
marker = L/'dual78.resume_once'
log = (L/'dual78.watch.log').open('a', buffering=1)
fcntl.flock(log, fcntl.LOCK_EX | fcntl.LOCK_NB)


def note(*args):
    print(time.strftime('%Y-%m-%dT%H:%M:%S%z'), *args, file=log, flush=True)


def hold(reason):
    note('HOLD', reason)
    raise SystemExit(2)


def checked(path, pin):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != pin:
        hold('digest ' + path.name)
    return data


def busy():
    # The shell remains present during admission, closeout, turn-over and native retries.
    for session in sessions:
        panes=sp.run(['tmux','list-panes','-t','='+session,'-F','#{pane_dead}'],
                     stdout=sp.PIPE,stderr=sp.DEVNULL,text=True)
        if '0' in panes.stdout.split():
            return True
    pattern = (r'^([^ ]*/)?((ba)?sh .*chain_prod_held31.sh held31_gpu1 |'
               r'python[^ ]* .*(ledger_4090_held31.py (supervise|worker) --job | - )'
               r'jobs/held31_gpu1/held31_certificate_s0[78]\.json( |$))')
    rc = sp.run(['pgrep','-u',str(os.getuid()),'-f',pattern],stdout=sp.DEVNULL).returncode
    if rc not in (0,1):
        raise RuntimeError('process lookup')
    return rc == 0


def inspect():
    text = (L/'chain.log').read_text()
    closed = []
    for name in names:
        rc = L/(name+'.rc')
        matches = re.findall(r'^CLOSED '+name+r' (.*)$', text, re.M)
        if matches:
            if len(matches)!=1 or matches[0].split()[:2]!=['4817','4975485'] or not rc.is_file() or rc.read_text().strip()!='0':
                hold('closure conflict '+name)
            closed.append(name)
    if closed != list(names[:len(closed)]):
        hold('order conflict')
    if len(closed)==2:
        note('DONE', *closed)
        return True
    name = names[len(closed)]
    if busy():
        note(name,'active')
        return False
    time.sleep(5)
    if busy() or text != (L/'chain.log').read_text():
        note(name,'transition')
        return False
    if marker.exists():
        hold('one recovery already used')
    if not os.path.ismount('/home/thsxw/labdrive_home'):
        note('WAIT mount')
        return False
    if ('CHAIN_STOPPED at '+name in text or re.search(r'(?m)^STOP ', text)
            or (L/(name+'.rc')).exists()):
        hold('explicit exit or incomplete closure '+name)
    if not closed and (L/(names[1]+'.out')).exists():
        hold('08 evidence before 07 closure')
    src = checked(chain,'0068296aace2c6254d034ec7b5657c3aed9e1ddee002a631f22cd991c5af1ef5').decode()
    checked(program,'5873c81a93ef5b5d4ad4b536277e70bcd3a11a13ca4fce194666bd1dbed7cbc1')
    order = checked(J/'ORDER.dual31.txt','25b444a81122a37391cf92d65dcb19c3577a26eb9a494e2507da3540bba53e8c').decode().splitlines()
    for row in order[len(closed):]:
        job, pin, _, _, _ = row.split()
        spec = json.loads(checked(J/(job+'.json'),pin))
        out, ctl = Path(spec['out']),Path(spec['ctl'])
        if any((out/f).exists() for f in ('RESULT.json','LEDGER.jsonl','HEADER.json')):
            hold('completion evidence without closure '+job)
        if out.exists():
            if not (out/'JOB.json').is_file():
                hold('missing job identity '+job)
            checked(out/'JOB.json',pin)
        if ctl.exists() and (not (ctl/'JOB_SHA256').is_file() or (ctl/'JOB_SHA256').read_text().strip()!=pin):
            hold('control digest '+job)
        status=L/(job+'.out')
        if status.exists() and re.search(rb'(?m)^REFUSED',status.read_bytes()):
            hold('explicit refusal '+job)
        for f in [L/(job+'.err'),ctl/'STOP',*ctl.glob('worker_*.err')]:
            if f.exists() and re.search(rb'REFUSED|checkpoint|digest|input identity|action count|weights.*sha|different models|mismatch|SHA256|sha-256',f.read_bytes(),re.I):
                hold('refusal or identity conflict '+job)
    if closed:
        src=src.replace('done < "$P/jobs/$SET/ORDER.dual31.txt"','done < <(tail -n 1 "$P/jobs/$SET/ORDER.dual31.txt")')
        src=src.replace('RESUME held31_certificate_s07 held31_certificate_s08 dual','RESUME held31_certificate_s08 dual')
    if busy() or text!=(L/'chain.log').read_text():
        return False
    with marker.open('x') as once:
        print(time.time(),name,file=once,flush=True)
        os.fsync(once.fileno())
    note('RESUME_ONCE',name)
    # Same queue and job hashes. The original loader verifies and keeps earlier shards.
    cmd='umask 077; exec bash -c '+shlex.quote(src)+' chain_prod_held31.sh held31_gpu1 GPU-911e7491-9515-5b40-860a-2a3e24c60be8 >> log/held31_gpu1/chain.log 2>&1 < /dev/null'
    result=sp.run(['tmux','new-session','-d','-s',sessions[1],'-c',str(P),cmd])
    note('resume submission rc',result.returncode)
    if result.returncode:
        hold('submission failed')
    return False


while True:
    start=time.monotonic()
    try:
        if inspect():
            break
    except (OSError,RuntimeError) as exc:
        note('WAIT',type(exc).__name__)
    time.sleep(max(0,600-(time.monotonic()-start)))
