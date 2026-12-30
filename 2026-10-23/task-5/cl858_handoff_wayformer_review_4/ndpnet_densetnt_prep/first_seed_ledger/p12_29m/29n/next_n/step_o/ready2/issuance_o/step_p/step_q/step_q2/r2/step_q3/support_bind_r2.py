"""Bind trusted order and verify full original local audit in private. No SSH."""
import hashlib,json,sys,re,time
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[13]
A=T/'cl_mainline_coord_resume_20261226/takeover'
REQUEST='1d131d439c1d6ff8cbab8120d9e288870998c178d0943c27d8d3ecf00c79d59c'
REPLY='d562a78a8cac0d02fd61950df510399ca9f55f0a9d2f0e863ab331e37995eb53'
HOST='10.4.42.241'
FIXED=['NDP_INSTALL_ONCE','ND29Q3-SW01','ND29Q3-local','1','241','180']
def need(ok):
    if not ok:raise ValueError('support-hold')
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
    need(row[:6]==FIXED and row[8:]==['[C7601]','[C7602]'] and len(row)==10)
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
                  if re.match(r'^C760[12] ',x)])
    need(h(get(request))==h(get(D/'support_only.sh'))==REQUEST)
    entry=D/'dispatch3_r2.ps1'
    refs={'C7601':['sha','T5'+chr(92)+str((D/'support_only.sh').relative_to(T)),REQUEST],
          'C7602':['exec','T5'+chr(92)+str(entry.relative_to(T)),h(get(entry))]}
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
    need(set(out)=={'state','files','bytes','time_ns'} and out['state']=='SUPPORT_READ_BACK'
         and out['files']==valid and len(valid)==9 and out['bytes']==99295
         and type(out['time_ns']) is int and out['time_ns']>0)
def main():
    op,name,sha,receipt,path,code=json.load(sys.stdin)
    request=Path(path)
    raw=get(request)
    reply=get(D/'READBACK.json')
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
        print('SUPPORT_READ_BACK')
if __name__=='__main__':
    try:main()
    except BaseException:sys.exit(1)
