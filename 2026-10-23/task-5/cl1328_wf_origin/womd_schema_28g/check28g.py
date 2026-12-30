"""28G. Static comparisons of ordinary software source and public receipts only."""
import ast
import base64
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path, PurePosixPath

T = Path('D:/Codex/2026-10-23/task-5')
D = Path(__file__).resolve().parent
R = D / 'records'
def sha(b):
    return hashlib.sha256(b).hexdigest()

def verify(label, expected, observed):
    yes = type(observed) is type(expected) and expected == observed
    print(label, 'expected', repr(expected), 'observed', repr(observed),
          'MATCH' if yes else 'HOLD', file=log, flush=True)
    if not yes:
        raise SystemExit(2)

def row(text,n):
    return text.splitlines()[n-1].strip()

def rhs(text,n):
    return row(text,n).split('=',1)[1].strip()

def trace(spec):
    for p,h in spec['tools']:
        verify('工具 §5 '+p,h,sha((D/p).read_bytes()))
    parts = []
    for p,h in spec['tools'][1:]:
        parts.extend(json.loads(s) for s in (D/p).read_text(encoding='utf-8').splitlines())
    desc,*calls = parts
    verify('Codex PC 28G payload ids',list(range(1,28)),[x['n'] for x in calls])
    dangerous = re.compile(r'(?i)(?:^|[\s;&|{])((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|python|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    print('Scan source',desc['source'],file=log)
    for x in calls:
        i=x['n']
        common=desc['common'][:max(length for start,length in desc['length'] if start<=i)]
        command=common+desc['helpers'][x['v']]+x['cmd']
        verify(str(i)+' '+x['note']+' rc',0,x['rc'])
        verify(str(i)+' destructive/host verbs',[],dangerous.findall(command))
        verify(str(i)+' local creation',i==13,'CreateNew' in command)
    print('工具 13 local exclusive diagnostic file. 28 onwards: own new records, audit, handoff and receipt, manually scoped in §5.',file=log)

def inspect():
    manifest=(R/'inputs28g.json').read_bytes()
    verify('工具 §5 source description','3eb27d591ced1bf6e84c263a7cc50609bfb237e6bee03d88793008aff4995fbe',sha(manifest))
    spec=json.loads(manifest)
    data={}
    for i,(purpose,path,h) in enumerate(spec['refs'],1):
        b=(T/path).read_bytes()
        verify(purpose+' C%d '%i+path,h,sha(b))
        if i==4:
            data['deep_sha']=sha(b)
        if i in (1,2,4,6,8,9,10,11):
            data[i]=b if i==10 else b.decode('utf-8-sig')
    for k in (1,7):
        receipt=data[k+1].splitlines()
        verify('receipt fill %d'%k,'draft sha256 after fill: '+spec['refs'][k-1][2],receipt[1])
        verify('receipt result %d'%k,'RESULT: PASS',receipt[-1])
    lines=[s.split(' | ') for s in data[1].splitlines() if re.match(r'^C\d+ \| ',s)]
    verify('28G source rows',10,len(lines))
    for k,kind,p,h in lines:
        v=f'{k} {kind} {T/p[3:]} expected {h} | observed {h} | MATCH'
        verify('28G '+k+' in receipt (text only)',1,data[2].splitlines().count(v))
    for key in ['research-core','research-analysis']:
        ref=next(x.split()[1] for x in data[9].splitlines() if x.startswith(key+' '))
        verify('前提 §0,5 '+key+'/SKILL.md',ref,sha((Path('C:/Users/12254/.codex/skills')/key/'SKILL.md').read_bytes()))
    trace(spec)
    # Reproduce only the software lookup in build.py:16-26. No installer or package module is run.
    pkg=data[10]
    blob=base64.b64decode(pkg.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    src={}
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        descriptor=z.read('wf24/WF21.json')
        verify('§1 outer arguments, package and manifest',True,pkg.splitlines()[25].endswith((sha(blob)+' '+sha(z.read('MANIFEST.json'))).encode()))
        verify('§1 map matches grant28.py:17',True,sha(descriptor)==ast.literal_eval(rhs(data[11],17)))
        code=json.loads(descriptor)['code']
        wire=(json.dumps(code,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
        verify('§1 map size',81,len(code))
        verify('§1 code map vs cpu23.py:6',True,sha(wire)==ast.literal_eval(rhs(z.read('wf24/cpu23.py').decode(),6)))
        with zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip'))) as inner:
            for p in spec['inside']:
                if p.startswith('wf16/'):
                    raw=inner.read(p)
                    verify('前提 §1–4 map '+p,True,sha(raw)==code[p])
                else:
                    raw=z.read(p)
                    print('前提 §1,4 bound outer software '+p,file=log)
                src[p]=raw.decode('utf-8')
    compare(data,src)
    print('RESULT: PASS',file=log)

def compare(data,src):
    dep,old=data[4],data[6]
    def wf(k):
        return src['wf16/'+k+'.py']
    def r39(k):
        return wf('readers39/'+k)
    def is_at(text,n,t):
        verify('§1–4 L%d %s'%(n,t),True,t in row(text,n))
    def literal(t,n):
        return ast.literal_eval(rhs(t,n))
    verify('§1 deep import pin',literal(old,97),data['deep_sha'])
    # Local pure strings. Do not resolve, open, retain or echo any actual output locator.
    home=ast.literal_eval(ast.parse(rhs(wf('bound'),9),mode='eval').body.args[0])
    base=PurePosixPath(home)/ast.literal_eval(rhs(wf('bound'),10).split('/')[1])
    verify('§1 roots agree',True,base==PurePosixPath(literal(dep,95)))
    seeds=literal(dep,61)
    verify('§1 old strings',literal(old,99),seeds)
    verify('§1 producer integers',literal(wf('receipts'),6),tuple(map(int,seeds)))
    unit=ast.literal_eval(ast.parse(row(wf('operator_main'),22)).body[0].value.left)
    path=ast.parse(row(dep,359)).body[0].value.args
    for s in seeds:
        left=(unit%(int(s)%100),'private','REDUCED.bin')
        right=(ast.literal_eval(path[1].left)%s[-2:],ast.literal_eval(path[2]),ast.literal_eval(path[3]))
        verify('§1 suffix rule '+s[-2:],True,left==right)
    is_at(dep,364,'reduced_load(f.read())')
    is_at(old,452,'D.wf_reduced(')
    is_at(wf('output'),62,"_member('REDUCED.bin',data)")
    cols=literal(old,453)
    names=tuple(k.strip() for k in row(dep,368).split('=')[0].split(','))
    verify('§2 external tuple',cols,names)
    fields=tuple(x.strip() for x in row(wf('reduced'),78).split('=')[0].split(','))
    verify('§2 writer/restore aliases',('s','d','p','z',*cols[4:]),fields)
    is_at(wf('reduced'),75,'(s,draw,prelog,vars(z),loss,pair,stats,mu,receipt,rows,arms,b7)')
    is_at(wf('reduced'),60,'(loss,pair,receipt,frames,arms,b7)')
    is_at(wf('reduced'),69,'sid==a==b==row[0]')
    is_at(wf('reduced'),73,"(slots,outs,j,pw,mn,mode.astype('u1'))")
    is_at(wf('parent'),120,'len(out)==orig[1]')
    is_at(wf('paper_r2'),68,'result.stats if passed else result.archive')
    is_at(r39('items18_k31'),111,"'label_'")
    is_at(r39('items18_k31'),191,"key.startswith('label_')")
    is_at(r39('items18_k31'),228,'ci[1] < 0')
    is_at(wf('parent'),177,'usability_gate(stats)')
    is_at(r39('main'),48,'row.key,row.L')
    is_at(wf('contrast'),17,'f.totals[k]-f.baseline')
    is_at(wf('physical'),46,'set(by)==set(ids+list(outs))')
    is_at(wf('physical'),119,'native.menu(slots,outs)')
    verify('§3 arm ordering from both source expressions',ast.dump(ast.parse(rhs(wf('contrast'),6),mode='eval')),ast.dump(ast.parse(rhs(dep,73),mode='eval')))
    verify('§3 paired ordering',literal(wf('contrast'),7),literal(dep,74))
    expr=ast.parse(rhs(wf('contrast'),6),mode='eval').body
    prefix=ast.literal_eval(expr.left)
    tail=expr.right.args[0]
    lo,hi=map(ast.literal_eval,tail.generators[0].iter.args)
    labels=prefix+tuple(ast.literal_eval(tail.elt.left)%i for i in range(lo,hi))+literal(wf('contrast'),7)
    verify('§3 count',18,len(labels))
    verify('§3 CG S N6',('CG|F0','S|F0','N6|F0'),tuple(labels[i] for i in (1,2,12)))
    is_at(wf('supervisor'),201,"auth.reduction16==a.files['REDUCED.bin']")
    is_at(wf('supervisor'),203,'draw=auth.draw16,reservation=a.ticket.digest,qualification=a.qualification')
    is_at(wf('reduced'),79,'(cert.seed,draw,cert.reservation)')

if __name__=='__main__':
    with (R/'static28g.txt').open('x',encoding='utf-8',newline='\n') as log:
        inspect()
