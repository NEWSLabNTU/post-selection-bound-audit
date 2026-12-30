"""PC only. Exercise the new leaf at the old record boundary, with no provider."""
import contextlib
import hashlib
import json
from pathlib import Path
import traceback
from types import SimpleNamespace as Box

BASE = Path(__file__).resolve().parent
R = BASE/'records'
CASES = [["L1","source association"],["L2","source row reference"],["L3","target association"],["L4","target association"],["L5","source association"],["L6","native axes"],["L7","native axes"],["L8","native axes"],["L9","native axes"],["L10","TypeError:reason"],["L11","target identity"]]

def check(label, value, expected):
    print(label,'observed',value,'expected',expected,flush=True)
    if value != expected:
        raise AssertionError(label)

def pinned(path, digest):
    raw = path.read_bytes()
    check(path.name,hashlib.sha256(raw).hexdigest(),digest)
    return raw.decode('utf-8-sig').splitlines()

def in_memory():
    old = pinned(BASE.parent/'runtime/producer29i.py','ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4')
    code = pinned(BASE/'live29j.py','3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8')
    patch = pinned(BASE/'producer29i_live.diff','da3b5aae7edc92fb1a1988cf63f1ac549908c73e48977c026429071d954a2bd6')
    header = ['--- a/runtime/producer29i.py','+++ b/runtime/producer29i.py','@@ -46,6 +46,46 @@']
    expected = (header+[' '+s for s in old[45:48]]+
                ['+'+s for s in code[3:]+['','']]+[' '+s for s in old[48:51]])
    check('add only native return expression',patch == expected,True)
    candidate = old[:48]+[s[1:] for s in patch[6:-3]]+old[48:]
    ns = {}
    exec(compile('\n'.join(candidate)+'\n','<in-memory producer29i + exact 29j insertion>','exec'),ns)
    return ns['from_live'],ns['_deliver']

class Metadata:
    def __init__(self,*shape):
        self.shape = shape
    def forbidden(self,*a,**k):
        raise AssertionError('access to numeric values')
    __array__ = __getitem__ = __iter__ = __bool__ = forbidden

def case(name, convert, deliver):
    k = dict(recording_id='fiction',anchor_us=101,center_id='object')
    key = json.dumps(list(k.values()))
    wid = 'a'*64
    xy, mask = Metadata(30,2), Metadata(30)
    failure = name in ('FAILURE','L10')
    accepted, reason = (False, 'mask') if failure else (True, None)
    refs, complete, packs, binding = [], {}, {}, []
    for n,s in enumerate((20261006,20261007,20261008),2):
        row = dict(window_id=wid,key=dict(k),actions=[object() for _ in range(n)])
        ledger = Box(windows=[row],sha256=str(n)*64)
        values = (Metadata(n,6,60,5),Metadata(n,6),Metadata(n))
        if failure and n==3:
            values = None
        complete[s] = values
        refs.append((s,ledger,row,values))
        binding.append((s,ledger.sha256))
        packs[s] = dict(windows=ledger.windows, metadata={'rows':[{'key':key}]},
                        private={'window_id':(wid,)})
    fields = dict(key=key,predictions_by_seed=complete,target_xy=xy,mask_accepted=accepted,
                  mask30=mask,reason=reason,slot=0,window_id=wid)
    s, ledger, row, values = refs[1]
    if name=='L1': complete[s] = tuple(list(values))
    if name=='L2': ledger.windows[0] = dict(row)
    if name=='L3': fields['key'] = json.dumps(['fiction',101,'other'])
    if name=='L4': fields['window_id'] = 'b'*64
    if name=='L5': refs[1] = (s+1,ledger,row,values)
    if name=='L6': values[0].shape = (3,6,30,5)
    if name=='L7': values[0].shape = (3,6,60,2)
    if name=='L8': values[1].shape = (2,6)
    if name=='L9': values[2].shape = (3,1)
    if name=='L10': fields.pop('reason')
    if name=='L11': fields['slot'] = -1
    try:
        record = convert(sources=tuple(refs),**fields)
    except ValueError as exc:
        return str(exc)
    except TypeError as exc:
        if name=='L10' and 'reason' in str(exc) and 'required' in str(exc):
            print('L10 native error',str(exc))
            return 'TypeError:reason'
        raise
    if name not in ('OK','FAILURE'):
        raise AssertionError('unexpected acceptance '+name)
    check('member metadata and references '+name,
          len(record[2])==3 and all(a==s and b is l.sha256 and c is row and v is value
              for (a,b,c,v),(s,l,row,value) in zip(record[2],refs)),True)
    trace = []
    def inspect_only(k,p,y,ok,*,mask30,reason):
        trace.append(k is key and y is xy and ok is accepted and mask30 is mask and
                     reason is fields['reason'] and tuple(p)==tuple(complete)
                     and all(p[s] is v for s,v in complete.items()))
    deliver(inspect_only,record,0,tuple(binding),((key,wid),),packs)
    check('one unchanged delivery '+name, trace,[True])
    return 'passed'

def main():
    convert, deliver = in_memory()
    plan = (BASE/'PLAN_29J.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]
    check('plan id/expectation',[(r.split('\t')[0],r.split('\t')[4]) for r in plan],
          [tuple(pair) for pair in CASES])
    for name, expected in [['OK','passed'],['FAILURE','passed']]+CASES:
        check('CASE '+name,case(name,convert,deliver),expected)
    print('RESULT: PASS')

if __name__ == '__main__':
    with (R/'first_live.txt').open('x',encoding='utf-8',newline='\n') as fp:
        with contextlib.redirect_stdout(fp),contextlib.redirect_stderr(fp):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
