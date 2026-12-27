import hashlib,json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parent
old=root.parent/'cl999e'
T=root.parents[2]
D=T/'cl1120_dispatch_wf_census_rosters_142_and_autobot_export'
sha=lambda b:hashlib.sha256(b).hexdigest()
def eq(key,got,want):
    print(key,'expected',want,'observed',got,flush=True)
    if got!=want: raise ValueError(key)
def test(label,raw,n,dup,digest):
    rows=raw.decode('ascii').splitlines()
    pattern=r'[A-Za-z0-9_.-]+'+(r'\|[0-9]+\|ego' if label=='dev' else '')
    if not rows or rows!=sorted(rows) or any(not re.fullmatch(pattern,k) for k in rows) or raw!=(''.join(k+'\n' for k in rows)).encode():
        raise ValueError('format')
    if (len(rows),len(rows)-len(set(rows)),sha(raw))!=(n,dup,digest) or (label=='m0' and dup):
        raise ValueError('transfer')
def before():
    d=next(D.glob('DISPATCH*.md'))
    receipt=next(D.glob('CLAIMS_DISPATCH*.txt')).read_text(encoding='utf-8-sig').splitlines()
    eq('CL1120',sha(d.read_bytes()),'b4692d7d7fe0002292f0bb9ae9c5ce32bf091e61db524294faee8a2c7defa97c')
    eq('signed',receipt[1].split()[-1],sha(d.read_bytes()))
    eq('receipt',receipt[-1],'RESULT: PASS')
    report=(old/'REPORT_CL999E.md').read_bytes()
    eq('CL999E',sha(report),'dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33')
    for c,name in [('C06','ho7b_db_anchor_census.py'),('C07','assemble_exposure.py')]:
        eq(c,sha((old/'code'/name).read_bytes()),re.search('^'+c+r' .* ([a-f0-9]{64})$',report.decode(),re.M)[1])
    lines=(old/'records/sent_scripts_sha.txt').read_bytes().splitlines(True)
    print('Historical script ledger',len(lines),'lines, latest sha',sha(b''.join(lines)))
    eq('CL999E C59 original snapshot lines 1-10',sha(b''.join(lines[:10])),re.search(r'^C59 .* ([a-f0-9]{64})$',report.decode(),re.M)[1])
    eq('CL999E supplement line 11',lines[10].decode().split()[0],sha((old/'scripts/s1_241_flag_units.sh').read_bytes()))
    eq('dev job',sha((old/'scripts/e4_243_job.sh').read_bytes()),lines[4].decode().split()[0])
    for label,good,bad in [('m0',b'A\nB\n',b'A\nA\n'),('dev',b'A|1|ego\n',b'A|2|ego\n')]:
        args=good.count(b'\n'),0,sha(good)
        test(label,good,*args)
        eq(label+' valid','accepted','accepted')
        try: test(label,bad,*args)
        except ValueError: eq(label+' changed','rejected','rejected')
        else: raise ValueError('negative test')
def after(number):
    log=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(number+'_10.4.42.243')
    m=json.loads((log/'meta.json').read_bytes())
    print('SSH',number,m['start'],m['end'])
    eq('host',m['host'],'10.4.42.243')
    eq('rc',m['rc'],0)
    eq('request',m['request_sha256'],sha((root/'read243.sh').read_bytes()))
    eq('request log LF',sha((log/'request.txt').read_bytes().replace(b'\r\n',b'\n')),m['request_sha256'])
    b=(log/'stdout.txt').read_bytes()
    eq('stdout',sha(b),m['stdout_sha256'])
    eq('stderr bytes',len((log/'stderr.txt').read_bytes()),0)
    it=iter(b.splitlines(True))
    print(next(it).decode().strip())
    for _ in range(3):
        tag,path,_,expected,_,got=next(it).decode().split()
        eq(tag+' '+path,got,expected)
    print(next(it).decode().strip())
    results=[]
    for label,name in [('m0','m0_recordings.txt'),('dev','dev_window_keys.txt')]:
        tag,key,n,dup,digest=next(it).decode().split()
        eq('section',tag+' '+key,'DATA '+label)
        raw=b''.join(next(it) for k in range(int(n)))
        test(label,raw,int(n),int(dup),digest)
        results.append((label,root/name,raw,int(n),int(dup),digest))
    eq('tail',b''.join(it),b'END\n')
    for label,path,raw,n,dup,digest in results:
        with path.open('xb') as f: f.write(raw)
        data=path.read_bytes()
        test(label,data,n,dup,digest)
        print(path.name,'rows',n,'duplicates',dup,'sorted yes LF sha256',sha(data))
        eq('PC vs server '+label,sha(data),digest)
if sys.argv[1]=='before': before()
else: after(sys.argv[1])
print('PASS')
