"""Local administrative review by Codex board II. No remote requests or label authorization."""
import ast, hashlib, json, sys
from pathlib import Path
here = Path(__file__).resolve().parent
base = here.parents[1]
t = base/'cl1332_mtr_nuplan_118'
d = t/'dev08_29m'
e = t/'exec/dispositions'
r = base/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
f = (here/'records/c4_08_31.txt').open('x', encoding='utf-8')
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a):
    print(*a, file=f, flush=True)
    print(*a)
def eq(name,x,y):
    log(name,'observed',x,'expected',y)
    if x!=y: raise ValueError(name)
def pinned(p,h):
    b=p.read_bytes()
    eq(str(p.relative_to(base)),sha(b),h)
    return b
def txt(b): return b.decode('utf-8-sig').splitlines()
def only(lines,k):
    x,=[s[len(k):] for s in lines if s.startswith(k)]
    return x
def frame(lines,k): return json.loads(only(lines,k+' '))
def claims(lines,h):
    eq('document',only(lines,'draft sha256 after fill: '),h)
    eq('gate',lines[-1],'RESULT: PASS')
def raw(file,rc):
    b=(r/file).read_bytes()
    log(file,sha(b))
    ls=txt(b)
    eq(file+' rc',only(ls,'SSH_EXIT '),str(rc))
    return ls
log('review script',sha(Path(__file__).read_bytes()))
handoff=(d/'HANDOFF_DEV08_29M.md').read_bytes()
claims(txt((d/'CLAIMS_HANDOFF_DEV08_29M.txt').read_bytes()),sha(handoff))
extract=json.loads(pinned(d/'ORDER_08.in.json',only(txt(handoff),'C7163 | sha | ').split(' | ')[-1]))
eq('scope',(extract['seed'],extract['number'],extract['split'],extract['line'],extract['sentence']),(20261008,'08','dev',37,'句一'))
eq('permissions',list(extract['authority'].values()),[None,None])
def signed(p): return txt(pinned(base/p['path'],p['sha256']))
src=extract['ORDER_OWNER']['signed']
claims(signed(extract['receipt']),src['judgement']['sha256'])
words,jud,rec=map(signed,[src['words'],src['judgement'],src['record']])
eq('owner message',words[0],extract['owner_message'])
eq('words',words[1:3],['MTR nuPlan 08 的两句处置我签，原文见下面这份的第三节。','签这两句不批读标签，08 的判定和评分仍各自报我。'])
eq('record',rec[2:4],words[1:3])
eq('rationale',jud[36],'> '+extract['ORDER_RULING']['rationale'])
eq('drafter does not sign',extract['ORDER_RULING']['reviewer'],None)
i=frame(raw('dev08_118_I01.txt',0),'COMPLETE')
b=frame(raw('dev08_118_B01.txt',3),'B10')
flags=frame(raw('dev08_cause28_r2_D01_flags01.txt',0),'D01_FLAGS')
j=frame(raw('dev08_cause28_r2_J01.txt',0),'REVIEW')
c=raw('dev08_118_C34_31A01.txt',0)
req=txt(pinned(e/'DEV08_C34_31A01.sh',only(c,'SCRIPT_SHA256 ')))
eq('issuer bytes',sha(ast.literal_eval(ast.parse(req[8]).body[0].value.args[0].args[0])),sha((e/'dispositions08.py').read_bytes()))
for key,x in [('i01',i),('b01',b),('proof',j['proof'])]:
    eq(key+' complete original binding',ast.literal_eval(only(req,key+'='))==x,True)
eq('J01 command',sha(ast.literal_eval(only(req,'jreq='))),sha((t/'run_dev08_118_pc01/b01_j01_owner_pc28/PENDING_J01.sh').read_bytes()))
eq('original 08',(i['seed'],i['n_windows'],i['actions'],i['rc']),(20261008,2915,2563170,0))
eq('original B10',(b['orders'],b['over_1mm'],b['top1_changes'],b['status']),(12800,3914,0,'over_line'))
eq('original D01',flags['rules'],dict(D1=True,D2=False,D3=False,D4=True))
eq('original J01',(j['stage'],j['rc'],j['state'],j['rules']),('J01',0,'checked',dict(N1=True,N2=True,N3=True,N4=True)))
x,y=frame(c,'C3'),frame(c,'C4')
eq('C3',(x['seed'],x['windows'],x['actions'],x['b10'],x['rank']),(i['seed'],i['n_windows'],i['actions'],b['status'],'pass'))
eq('C4',(y['seed'],y['rules'],y['b10'],y['resolved'],y['status']),(i['seed'],j['rules'],x['receipts']['B10'],True,'complete'))
ob=(e/'ORDER_OWNER_08_31A01.json').read_bytes()
eq('owner unchanged except two live references',json.loads(ob)==dict(extract['ORDER_OWNER'],b10_sha256=y['b10'],investigation_sha256=y['investigation']),True)
eq('owner decision',json.loads(ob)['decision'],'include')
log('ORDER_OWNER',sha(ob),'B10',y['b10'],'investigation',y['investigation'])
log('Original no-label disposition reviewed. No F3 or scoring permission.')
log('RESULT: PASS')
