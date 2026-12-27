"""PC waiter. Reads 241 with look241.sh every PERIOD seconds; never starts, stops or writes anything on 241.
Exit 0: a complete look shows no process naming HP07-a05. Exit 3: six failed or incomplete looks in a row. Exit 4: 30 h passed.
Self-test: wait_a05.py --test SAVED_LOOK"""
import datetime,hashlib,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
T5=HERE.parents[4]
SSH=T5/'cl131_post_seed2_tools/phase_b/ssh_log.py'
LOOK=HERE/'look241.sh'
LOOK_SHA='04841ae02a3ae4def817dd0f175755018a017a8695aa9e2e372ecf9afd2eb1f2'
PERIOD,LIMIT,BAD=1800,30*3600,6
def judge(text):
    """'present', 'gone' or 'incomplete'. 'gone' needs every section of the look to be there."""
    marks=['newslab-server-241','== compute processes','gpu_uuid, pid, used_gpu_memory [MiB]','index, memory.total','== processes naming HP07-a05','== home bytes','== our root','== end']
    at=-1
    for m in marks:
        at=text.find(m,at+1)
        if at<0:return 'incomplete'
    body=text.split('== compute processes',1)[1].replace('== processes naming HP07-a05','')
    return 'present' if 'HP07-a05' in body or '3107205' in body else 'gone'
def test(path):
    s=Path(path).read_text(encoding='utf-8',errors='replace')
    none='\n'.join(l for l in s.splitlines() if 'HP07-a05.code' not in l and '3107205' not in l)
    one='\n'.join(l for l in s.splitlines() if '3107205' not in l)
    rows=[('saved look','present',judge(s)),('all a05 lines removed','gone',judge(none)),('off the card, other a05 processes left','present',judge(one)),
          ('cut before the end','incomplete',judge(none.split('== our root')[0])),('empty','incomplete',judge(''))]
    for n,e,o in rows:print('PASS' if e==o else 'FAIL',n,'expected',e,'observed',o)
    sys.exit(any(e!=o for _,e,o in rows))
def say(*a):print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'),*a,flush=True)
def main():
    if hashlib.sha256(LOOK.read_bytes()).hexdigest()!=LOOK_SHA:raise SystemExit('look241.sh digest')
    t0=time.monotonic(); bad=0; n=0
    while time.monotonic()-t0<LIMIT:
        n+=1
        try:
            p=subprocess.run([sys.executable,'-B',str(SSH),'10.4.42.241','--script',str(LOOK),'--timeout','60'],cwd=T5,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=180)
            text=p.stdout.decode('utf-8','replace'); state=judge(text) if p.returncode==0 else 'incomplete'
        except subprocess.TimeoutExpired:
            text='';state='incomplete'
        with (HERE/('wait_%03d.txt'%n)).open('x',encoding='utf-8') as f:f.write(text)
        say(n,state)
        if state=='gone':return 0
        bad=bad+1 if state=='incomplete' else 0
        if bad>=BAD:return 3
        time.sleep(300 if bad else PERIOD)
    return 4
if __name__=='__main__':
    if sys.argv[1:2]==['--test']:test(sys.argv[2])
    rc=main(); say('exit',rc); sys.exit(rc)
