from pathlib import Path
import datetime,json,hashlib,subprocess,re,sys,time,os
o=Path(__file__).resolve().parent
w=o.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log.py'
a=o/'progress.sh'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='4df0e57de0a57252bfb1fc4132e6bd24ecc977a49099b83459c18e84c4d41376'
assert hashlib.sha256(w.read_bytes()).hexdigest()=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
start=time.monotonic()
seen=0
while True:
    tag=datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    p=subprocess.run([sys.executable,'-B',str(w),'10.4.42.243','--script',str(a),'--timeout','100'],capture_output=True)
    data=(p.stdout+p.stderr).decode('utf-8','replace')
    with (o/'records'/('monitor_'+tag+'.txt')).open('x',encoding='utf-8') as out:out.write(data)
    status=re.search(r'\[ssh_log\] #(\d+) host=10.4.42.243 rc=(\S+)',data)
    if status is None or status[2]!='0':
        print(tag,data[-400:],flush=True)
        raise SystemExit(2)
    lines=data.splitlines()
    print(tag,status[1],next((x[:200] for x in lines[::-1] if re.match(r'^20\d\d-.*(EXPORT|INDEPENDENT|HASH_BEGIN|SEED_PASS|TRIAL_PASS|sidecars|FREE_243)',x)),'-'),flush=True)
    if re.search('^EXIT ',data,re.M):
        print(data[-1900:],flush=True)
        break
    if 'RUNNING' not in data or 'Traceback' in data:raise SystemExit(data[-550:])
    if time.monotonic()-start>=int(sys.argv[1]):break
    time.sleep(int(sys.argv[2]))
