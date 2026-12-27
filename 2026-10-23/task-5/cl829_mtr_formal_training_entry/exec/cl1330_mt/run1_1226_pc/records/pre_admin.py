from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

f=root/'cl131_post_seed2_tools/phase_b/ssh_log/12690_10.4.42.241'
m=json.loads((f/'meta.json').read_bytes())
say(f,m)
b=(mt/'pc_prep_1226_b/admin241.sh').read_bytes()
ck('request pin',sha(b),'b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99')
ck('meta',(m['n'],m['host'],m['request_sha256'],m['rc']),(12690,'10.4.42.241',sha(b),0))
r=(f/'request.txt').read_bytes()
say('raw sha',sha(r),'crlf count',r.count(b'\r\n'))
ck('request normalized',r.replace(b'\r\n',b'\n')==b,True)
for k in ('stdout','stderr'):
    ck(k,sha((f/(k+'.txt')).read_bytes()),m[k+'_sha256'])
ck('error empty',m['stderr_sha256'],sha(b''))
s=(f/'stdout.txt').read_text(encoding='utf8')
say(s)
for item in ['hostname observed newslab-server-241 expected newslab-server-241','login observed thsxw expected thsxw','uid observed 1000090 expected 1000090','root absent','parent.txt absent','same_uid_run_count 0 expected 0','RELEASE.json exists -rw------- 1000090','signed exists drwx------ 1000090','watch exists drwx------ 1000090']:
    ck(item,item in s.splitlines(),True)
for key,count,limit in [('available_bytes ',2,20000000000),("MemAvailable:': ",2,24000000000)]:
    v=list(map(int,re.findall(key+r'(\d+)',s)))
    ck(key+'count',len(v),count)
    ck(str(v)+' >= '+str(limit),min(v)>=limit,True)
ck('idle and no wait',re.findall(r'cpu(\d+) idle% iowait% 100\.0 0\.0',s),'9 10 12 13 14 19 20 23'.split())
ck('swap',"swap_delta_pages {'pswpin': 0, 'pswpout': 0}" in s,True)
ck('after',sha(src.read_bytes()),sys.argv[1])
