"""Original holder, single approved size-only inventory. Never retry."""
import os, sys, subprocess, datetime, re, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from custody import verify,sha,need,D,HOST,RUN,BASIS
def now():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def write(suffix,row):
    with (D/(RUN+suffix)).open('x',encoding='ascii') as f:
        json.dump(row,f,indent=2)
        f.flush()
        os.fsync(f.fileno())
def main():
    need(sys.argv[1:]==[RUN] and sys.flags.isolated and sys.dont_write_bytecode)
    versions,h,wrapper=verify()
    log=wrapper.parent/'ssh_log'
    need(h.encode() not in (log/'index.jsonl').read_bytes())
    need(not (D/(RUN+'.exit.json')).exists())
    script=D/'only_m.sh'
    need(sha(script.read_bytes())==h)
    write('.once.json',dict(run=RUN,host=HOST,role='original AutoBot heldout',basis=BASIS,
        request_sha256=h,caller_sha256=sha(Path(__file__).read_bytes()),time=now(),
        state='LOCK_ON_ISSUE',retry=False,scope='one metadata pass only, not HP07 or H0'))
    result=dict(run=RUN,basis=BASIS,status='LOCK',exit=None,retry=False)
    try:
        p=subprocess.run([sys.executable,'-IB',str(wrapper),HOST,'--script',str(script),'--timeout','120'],
                         stdin=subprocess.DEVNULL,capture_output=True)
        result['wrapper_exit']=p.returncode
        matches=[json.loads(l) for l in (log/'index.jsonl').read_bytes().splitlines() if h.encode() in l]
        need(len(matches)==1)
        r=matches[0]
        need(r['request_sha256']==h and r['host']==HOST)
        result.update(exit=r['rc'],ssh=r['n'],start=r['start'],end=r['end'])
        folder=log/('%04d_%s'%(r['n'],HOST))
        out=(folder/'stdout.txt').read_bytes()
        err=(folder/'stderr.txt').read_bytes()
        need(sha(out)==r['stdout_sha256'] and sha(err)==r['stderr_sha256'])
        need(r==json.loads((folder/'meta.json').read_bytes()))
        need(p.returncode==0 and r['rc']==0 and not err and not p.stderr)
        m=re.fullmatch(rb'MATCH 4817 4817 4817 ([1-9][0-9]*)\n',out)
        need(m)
        result.update(status='MATCH',counts={s:4817 for s in versions},maximum_bytes=int(m[1]))
    except BaseException:
        result['status']='LOCK'
    finally:
        write('.exit.json',result)
    print(json.dumps(result))
    return 0 if result['status']=='MATCH' else 1
if __name__=='__main__':raise SystemExit(main())
