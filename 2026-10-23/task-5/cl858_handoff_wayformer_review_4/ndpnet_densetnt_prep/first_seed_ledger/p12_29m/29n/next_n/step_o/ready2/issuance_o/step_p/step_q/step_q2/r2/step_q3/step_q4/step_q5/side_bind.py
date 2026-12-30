"""Bind trusted order and verify full original local audit in private. No SSH."""
import hashlib,json,sys,re,time
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[15]
A=T/'cl_mainline_coord_resume_20261226/takeover'
REQUEST='db94c0e288b9758b755ab072780fad53713abe91292a3c221024fef05378e6df'
REPLY='5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c'
HOST='10.4.42.241'
FIXED=['NDP_INSTALL_ONCE','ND29Q5-SW01','ND29Q5-local','1','241','180']
def need(ok):
    if not ok:raise ValueError('side-hold')
def h(b):return hashlib.sha256(b).hexdigest()
def unique(items):
    d=dict(items)
    need(len(d)==len(items))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def get(p):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    return p.read_bytes()
def terms(row,now,claims,expected):
    need(row[:6]==FIXED and row[8:]==['[C7714]','[C8102]'] and len(row)==10)
    need(row[6:8]==['1798557000','1798560600'])
    need(row[6].isdigit() and row[7].isdigit() and int(row[6])<=now<int(row[7]))
    for k,v in expected.items():need(claims.get(k)==v)
    return int(row[7])
def check_order(name,sha,receipt,request):
    need(re.fullmatch(r'[A-Za-z0-9_-]+[.]md',name))
    path=A/name
    md=get(path)
    ack=get(A/('CLAIMS_'+path.stem+'.txt'))
    need(h(md)==sha and h(ack)==receipt)
    lines=ack.decode('utf-8-sig').splitlines()
    need(lines[0].startswith('commit_gate v6 on ') and lines[-1]=='RESULT: PASS'
         and lines[1]=='draft sha256 after fill: '+sha)
    text=md.decode('utf-8-sig').splitlines()
    need([x for x in text if x.startswith('Action:')]==['Action: run'])
    row,=[x.split(' | ') for x in text if x.startswith('NDP_INSTALL_ONCE')]
    claims=unique([(x.split(' | ')[0],x.split(' | ')[1:]) for x in text
                  if re.match(r'^C(?:7714|8102) ',x)])
    need(h(get(request))==h(get(D.parent/'side_only.sh'))==REQUEST)
    entry=D/'dispatch5.ps1'
    refs={'C7714':['sha','T5'+chr(92)+str((D.parent/'side_only.sh').relative_to(T)),REQUEST],
          'C8102':['exec','T5'+chr(92)+str(entry.relative_to(T)),h(get(entry))]}
    return terms(row,int(time.time()),claims,refs)
def post(raw,parts,valid,code):
    need(type(code) is int and code==0)
    need(parts['request.txt']==raw.replace(b'\n',b'\r\n'))
    m=parse(parts['meta.json'])
    need([parse(v) for v in parts['index.jsonl'].splitlines()]==[m])
    need(m['n']==1 and type(m['n']) is int and m['host']==HOST and m['start'] and m['end']
         and m['request_sha256']==h(raw) and type(m['rc']) is int and m['rc']==0
         and m['stdout_sha256']==h(parts['stdout.txt']) and m['stderr_sha256']==h(parts['stderr.txt'])
         and not parts['stderr.txt'])
    out=parse(parts['stdout.txt'])
    need(set(out)=={'state','files','bytes','time_ns'} and out['state']=='SIDE_READ_BACK'
         and out['files']==valid and len(valid)==3 and type(out['bytes']) is int and out['bytes']==28869
         and type(out['time_ns']) is int and out['time_ns']>0)
def main():
    op,name,sha,receipt,path,code=json.load(sys.stdin)
    request=Path(path)
    raw=get(request)
    reply=get(D.parent/'side_expected.json')
    need(h(raw)==REQUEST and h(reply)==REPLY)
    root=request.parent/'ssh_log'
    need(root.resolve(strict=True)==root)
    if op=='before':
        need(not list(root.iterdir()))
        print(check_order(name,sha,receipt,request))
    else:
        need(op=='after')
        call=root/('0001_'+HOST)
        idx=root/'index.jsonl'
        need(set(root.iterdir())=={idx,call} and call.resolve(strict=True)==call)
        names={'request.txt','stdout.txt','stderr.txt','meta.json'}
        need(set(call.iterdir())=={call/n for n in names})
        parts={n:get(call/n) for n in names}
        parts['index.jsonl']=get(idx)
        post(raw,parts,parse(reply),code)
        print('SIDE_READ_BACK')
if __name__=='__main__':
    try:main()
    except BaseException:sys.exit(1)
