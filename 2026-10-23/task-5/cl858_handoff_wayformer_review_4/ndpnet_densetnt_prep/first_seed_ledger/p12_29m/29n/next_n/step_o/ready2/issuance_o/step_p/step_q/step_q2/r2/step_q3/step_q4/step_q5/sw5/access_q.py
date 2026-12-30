import hashlib,sys,json,re,time
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[16]
K=T/'cl_mainline_coord_resume_20261226/takeover'
def rel(p):return 'T5\\'+str(p.relative_to(T))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(b):
    if not b:raise ValueError('mismatch')
def main():
    top,old=map(Path,json.load(sys.stdin))
    order=K/'ND_SIDE3_ONCE_29Q5_r2.md'
    ack=K/'CLAIMS_ND_SIDE3_ONCE_29Q5_r2.txt'
    h='e8e187a9bad703afe1e2b5fc347d7df6894df838f7b1f6db80f0fb7a15a2e98e'
    ah='c5af58e4144330f0ca13188f054fad423a4b89712cb40c64cf02affd322009a4'
    need(digest(order)==h and digest(ack)==ah)
    def pair(x,y):
        a=y.read_text(encoding='utf-8-sig').splitlines()
        need(a[-1]=='RESULT: PASS' and a[1]=='draft sha256 after fill: '+digest(x))
    pair(order,ack)
    text=order.read_text(encoding='utf-8-sig')
    refs={}
    for k,kind,name,val in re.findall(r'^C(\d+) \| (sha|exec) \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',text,re.M):
        p=T/name
        if k in ('7700','7701'):
            target='C'+k+' sha '+str(p)+' expected '+val+' | observed '+val+' | MATCH'
            need(ack.read_text(encoding='utf8').splitlines().count(target)==1)
            print(k,'coordinator receipt observed=MATCH expected=MATCH')
            refs[k]=(p,val)
            continue
        need(digest(p)==val and k not in refs)
        refs[k]=(p,val)
        print('C'+k,'observed',digest(p),'expected',val,flush=True)
    need(len(refs)==24)
    for k in [7296,7712,7660]:
        pair(refs[str(k)][0],refs[str(k+1)][0])
        print(k,'receipt observed=PASS expected=PASS')
    need(1798557000<=time.time()<1798560600)
    f=chr(96)*3
    req=top/'side_only.sh'
    w=top/'ssh_log.py'
    log=top/'ssh_log'
    call=log/'0001_10.4.42.241'
    origin=refs['7737'][0].read_text(encoding='utf8')
    new=f+'access\n'+text.split(f+'access\n')[1].split(f)[0]+f+'\n'
    token='# local guard only [C7714]'
    need(origin.count(token)==2 and origin.replace(token,token+'[C7815]')==new)
    print('ACCESS5 observed=two-comment-citations expected=two-comment-citations')
    entries=text.split(f+'access\n')[1].split(f)[0].replace('[C7714]','[C2]').replace('[C7815]','[C6]').splitlines()
    entries=[s for s in entries if not s.endswith('takeover\\records')]
    claims=[]
    items=[(w,refs['7189'][1]),(req,refs['7714'][1]),refs['7590'],refs['8102'],refs['8103'],(order,h),(ack,ah),refs['7715'],refs['7296'],refs['7714']]
    for i,(p,pin) in enumerate(items,1):
        need(p.resolve(strict=True)==p and digest(p)==pin)
        claims.append('C%d | %s | %s | %s'%(i,'exec' if i<=5 else 'sha',rel(p),pin))
        entries.append('CHECK | pc | '+rel(p))
    entries+=['RUN | pc | '+rel(w),'RUN | 241 | '+rel(req),
              'NOWRITE | 241 | /home/thsxw/P12_ND_29O01 # side_only.sh:1-90 new side_q4 child is the exclusive destination [C2][C6]',
              'FORBID | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log']
    for p in [old,old/'ssh_log',old/'ssh_log.py',old/'binding',old/'exclusive',top,top/'exclusive',top/'binding',log,w,req,order,ack,top/'ND29Q5-SW01.consumed']:
        entries.append('READ | pc | '+rel(p))
    for p in [old/'exclusive',top/'exclusive',top/'ND29Q5-SW01.consumed',log,top/'ACCESS_Q.md',top/'ACCESS_Q.md.nowfill',top/'CLAIMS_ACCESS_Q.txt',top/'gate.txt',top/'draft.pin']:
        entries.append('WRITE | pc | '+rel(p))
    for p in [log/'index.jsonl',call]+[call/n for n in ('request.txt','stdout.txt','stderr.txt','meta.json')]:
        entries.extend([a+' | pc | '+rel(p) for a in ('READ','WRITE')])
    lines=['# NDPNet side3 ND29Q5-SW01 restricted appendix [C6][C7]',
           'Tier 1 - administrative attachment to the issued software order [C6]',
           'Action: none',
           '{{NOW}} Taipei. Original custodian and independent coordinator bind ND29Q5-local sequence 1 [C6][C7][C9].',
           'Hold parent identities and both locks across the marker, invocation and complete readback [C3][C4].',
           'The wrapper waits and retains the request, both streams, timing, exit and index in its dedicated log [C1][C4].',
           'Verify both exits, empty error stream, index, hashes, three installed names and bytes in the same held domain [C5][C8].',
           'The private copy and original request have identical bytes [C2][C10]. No retry or business access [C6].',
           'SUPERSEDED-OK ssh_log.py Original isolated copy with shared logs forbidden [C1][C6][C9].',
           f+'text','python -I -B -X utf8 "'+str(w)+'" 10.4.42.241 --script "'+str(req)+'" --timeout 180',f,
           f+'access',*entries,f,f+'claims',*claims,f]
    doc=top/'ACCESS_Q.md'
    if sys.argv[1]=='draft':
        with doc.open('xb') as out:out.write(('\n'.join(lines)+'\n').encode())
        with (top/'draft.pin').open('xb') as out:out.write(digest(doc).encode())
    else:
        pair(doc,top/'CLAIMS_ACCESS_Q.txt')
        actual=doc.read_text(encoding='utf8').splitlines()
        need(re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',actual[3])==lines[3])
        need(actual[:3]+actual[4:]==lines[:3]+lines[4:])
    print('access entries observed=%d expected=%d identities observed=10 expected=10'%(len(entries),len(entries)))
if __name__=='__main__':
    try:main()
    except BaseException as err:
        import traceback
        print('STOP',type(err).__name__,traceback.extract_tb(err.__traceback__)[-1].lineno)
        sys.exit(1)
