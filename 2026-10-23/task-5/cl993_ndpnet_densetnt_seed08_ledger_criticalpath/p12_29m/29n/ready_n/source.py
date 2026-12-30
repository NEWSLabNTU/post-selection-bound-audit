"""Pure static source trace. Open only the pinned software or administrative references.
Never resolve an operand embedded in a document. No inventory, study file or historic log.
"""
from pathlib import Path
import ast
import hashlib
import json
import re
D=Path(__file__).resolve().parent
T=D.parents[3]
pins=json.loads((D/'sources.json').read_bytes())
def check(label,x,y=True):
    print(label,'observed=',x,'expected=',y,flush=True)
    if x!=y:
        raise AssertionError(label)
src={}
for name,(p,h) in pins.items():
    raw=(T/p).read_bytes()
    check(name+' ordinary source',hashlib.sha256(raw).hexdigest()==h)
    src[name]=raw.decode('utf-8-sig')
def named(k,c):
    row,=[r.split(' | ') for r in src[k].splitlines() if r.startswith(c+' | sha | ')]
    return [row[2][3:].replace(chr(92),'/'),row[3]]
for x,c,y in (('A1','C34','A2'),('A2','C01','A3'),('A3','C01','A4'),('A6','C01','A3'),
              ('A6','C04','A8'),('A6','C06','A9'),('A6','C14','A11'),('C6017','C33','C6012')):
    check(x+' '+c+' names '+y,named(x,c)==pins[y])
check('actual writer distinguished from earlier prototype',named('A4','C03')[1]!=pins['A9'][1])
check('R-2 and R-3 scope',all(v in src['A3'] for v in ('R-2','R-3','无标签','逐位相同')))
check('k31 receipt',src['A7'].splitlines()[1]=='draft sha256 after fill: '+pins['A6'][1] and
    src['A7'].splitlines()[-1]=='RESULT: PASS')
check('k31 report',all(v in src['A6'] for v in ('R-1 至 R-5 通过','读回逐字节相同','未打开原始评估分片')))
def assignment(txt,k):
    a,=[v.value for v in ast.parse(txt).body if isinstance(v,ast.Assign)
       and len(v.targets)==1 and isinstance(v.targets[0],ast.Name) and v.targets[0].id==k]
    return a
def constant(k,u):
    return ast.literal_eval(assignment(src[k],u))
def match(a,b):
    return type(a) is str and bool(re.fullmatch('[0-9a-f]{64}',a)) and a==b
def function(txt,key):
    f,=[i for i in ast.parse(txt).body if isinstance(i,ast.FunctionDef) and i.name==key]
    return f
def closed(a,expected):
    return isinstance(a,ast.Call) and ast.unparse(a.func)=='dict' and not a.args and (
        [(e.arg,ast.dump(e.value)) for e in a.keywords]==
        [(k,ast.dump(ast.parse(v,mode='eval').body)) for k,v in expected])
def schema(txt):
    fn=function(txt,'project')
    history,=[n.value for n in fn.body if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='history']
    out,=[n.value for n in ast.walk(fn) if isinstance(n,ast.Return)]
    return closed(history,[
        ('slot_ids','slots'),('cand_ids','cand'),('s0_obj_trajs','full.tolist()'),
        ('s0_obj_trajs_mask','valid.tolist()'),('cand_obj_trajs','f[n+1:].tolist()'),
        ('cand_obj_trajs_mask','mask[n+1:].tolist()')]) and closed(out,[
        ('id','w'),('fold','fold(w)'),('speed','speed'),('context','context.tolist()'),('history','history'),
        ('eligible_context','bool(L)'),('N','n+L'),('L','L')])
def cutoff(txt):
    return all(i in txt for i in ('len(s.timestamps_seconds)==21','len(s.dynamic_map_states)<=21',
        'not s.tracks_to_predict and not s.objects_of_interest','all(len(t.states)==21 for t in s.tracks)',
        'pose=by[ids[0]].states[20]','slots=m["roster"];cand=m["outside"]',
        'full=np.zeros((32,21,39),np.float32)','f[~mask]=0.','context=fx.ctx_vec(full,valid) if L else np.zeros(18)',
        'speed=float(np.hypot(*f[0,20,35:37].astype(float)))'))
def wire(txt):
    calls=[n for n in ast.walk(function(txt,'generate')) if isinstance(n,ast.Call) and
           ast.unparse(n.func)=='f.write']
    return len(calls)==1 and ast.dump(calls[0])==ast.dump(ast.parse(
         'f.write(json.dumps(row, allow_nan=False, sort_keys=True, separators=(",",":")).encode()+b"\\n")',
         mode='eval').body) and all(i in txt for i in ('row = h.project(m, scene)','cutoff(scene)',
         'verify_payload(raw, m)','with OUT[tag].open("xb")','need(chunk == b.read(1<<20)','digest(OUT["a"])'))
v=src['A9']
check('top8 and nested6 exact',schema(v))
check('reject nested spread',schema(v.replace('dict(slot_ids=slots,','dict(**other,slot_ids=slots,',1)),False)
check('reject top spill',schema(v.replace('dict(id=w,fold=','dict(id=w,other=1,fold=',1)),False)
check('reject changed nested source',schema(v.replace('slot_ids=slots','slot_ids=cand',1)),False)
check('cutoff and projection',cutoff(v))
check('reject 22',cutoff(v.replace('len(t.states)==21','len(t.states)==22',1)),False)
check('CL162 contextual input',pins['A11'][1] in v and 'def ctx_vec(s0_trajs, s0_mask)' in src['A11'])
check('single wire',wire(src['A8']))
check('reject other row',wire(src['A8'].replace('f.write(json.dumps(row,','f.write(json.dumps(other,',1)),False)
s,=[x for x in src['A6'].splitlines() if x.startswith('C05 | line | ')]
h,=re.findall('[0-9a-f]{64}',s)
check('reference from original comparison',s.split(' | ')[3]=='27' and 'k31_a.jsonl' in src['A6'].splitlines()[5])
check('exact K31 reference',match(h,constant('bReader','FEATURES_SHA')))
check('reject changed reference',match(('0' if h[0]!='0' else '1')+h[1:],constant('bReader','FEATURES_SHA')),False)
check('fixed directory and filename',ast.literal_eval(assignment(src['A8'],'ROOT').args[0])==
      ast.literal_eval(assignment(src['bReader'],'H').args[0]) and
      ast.literal_eval(assignment(src['bReader'],'FEATURES').right)=='k31_a.jsonl' and
      'ROOT/("k31_"+t+".jsonl")' in src['A8'])
bind=assignment(src['A8'],'BIND')
win,=[ast.literal_eval(v) for key,v in zip(bind.keys,bind.values) if ast.unparse(key)=='WIN']
check('native in K31 matches B',match(win,constant('packet','INDEX')))
check('R9 intake pins',all(json.loads(src['software'])[k]==pins[n][1] for k,n in
      [('bridge/transfer.py','packet'),('bridge/reader.py','bReader')]))
src['req']='\n'.join(src['req'].splitlines()[4:-1])
for role,tag,key in [('native','packet','INDEX'),('cache','bReader','CACHE_SHA'),('features','bReader','FEATURES_SHA')]:
    check(role+' original to custodian',match(constant(tag,key),constant('anchor',key))
          and match(constant('anchor',key),constant('req',key)))
    check(role+' prior independent correspondence','REFERENCE '+role+' PATHS_EQUAL True PINS_EQUAL True' in src['C6012'])
check('registered complete native',all(k in src['C6068'] for k in ('whole projection observed True expected True',
      'ADMIN ONLY issued=reviewed True issued=requested True reviewed=requested True all True'))
      and src['C6068'].splitlines()[-1]=='RESULT: PASS')
check('registered cache only','CACHE ONLY issued=requested True' in src['C6068'] and
      'CL279_WOMD_CACHE_PIN_MATCH True' in src['C6012'])
check('original fold contract',all('womd-fold-v1|' in src[k] for k in ('A9','A8','primitive')))
check('matching B4 scope',all(w in src['bReader'] for w in ('order==basis','folds==basis','independent_unlabelled_match')))
print('STATIC ORIGINS MATCH. Three file declarations. Nine B4 roles retained. No current bytes or access asserted.')
