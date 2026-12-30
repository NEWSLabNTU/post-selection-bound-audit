"""Static ordinary sources only. All operands are explicit local code, public orders or handoffs."""
import ast
import hashlib
import json
import re
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent.parent


def check(name, got, want):
    print(name, 'observed='+str(got), 'expected='+str(want),flush=True)
    if got != want:
        raise AssertionError(name)


def digest(v):
    return hashlib.sha256(v).hexdigest()


def pin_only(pairs):
    d = dict(pairs)
    if len(pairs) != len(d):
        raise ValueError('duplicate manifest key')
    return d


def const(src,name):
    t=ast.parse(src)
    vals=[n.value.value for n in t.body if isinstance(n,ast.Assign)
          and any(isinstance(v,ast.Name) and v.id==name for v in n.targets)
          and isinstance(n.value,ast.Constant)]
    if len(vals)!=1:
        raise ValueError(name)
    return vals[0]


targets={}
pins={}
for row in (here/'sources29b.tsv').read_text(encoding='utf8').splitlines():
    n,p,h=row.split('\t')
    targets[int(n)]=p
    pins[int(n)]=h
check('inventory',list(targets)==list(range(1,63)),True)
check('unique-paths',len(set(targets.values())),62)
material={}
for n in [2,1,*range(3,63)]:
    data=(root/targets[n]).read_bytes()
    check('C%02d original'%n,digest(data),pins[n])
    if n==2:
        c=data.decode('utf-8-sig').splitlines()
        check('receipt',c[-1],'RESULT: PASS')
        check('receipt links dispatch',c[1]=='draft sha256 after fill: '+pins[1],True)
    if n in [20,21,22,23,27,28,34,37,45,46,47,48,52]:
        material[n]=data.decode('utf-8-sig')
tree=json.loads(material[21], object_pairs_hook=pin_only)
outer=json.loads(material[23],object_pairs_hook=pin_only)
rows=[line.split('\t') for line in material[22].splitlines()]
check('r4 three manifests pinned', [pins[n] in material[20].splitlines()[4] for n in [21,22,23]], [True]*3)
check('tree names', len(tree),96)
check('outer names',len(outer),6)
check('layout raw',tree['LAYOUT.tsv']==pins[22],True)
check('layout triplets',all(len(row)==3 for row in rows),True)
check('layout unique',len(rows)==len(set(row[0] for row in rows))==90,True)
check('layout against tree',[i for i,(name,h,_) in enumerate(rows,1) if tree.get(name)!=h],[])
# These are code manifests. The non-code sources of T1 are never opened or discovered by this script.
for i in (24,25):
    check('C%02d in outer'%i,outer.get(Path(targets[i]).name)==pins[i],True)
for i in range(26,45):
    rel=targets[i].split('/join30/tree/')[1]
    check('C%02d in tree'%i,tree.get(rel)==pins[i],True)
for i in (27,28):
    check('C%02d explicit layout'%i,const(material[i],'LAYOUT')==pins[22],True)
check('bridge reader',const(material[34],'READER')==pins[38],True)
# Distinguish the view record actually constructed in the writer from the usability decision.
mod=ast.parse(material[37])
scoring=next(n for n in mod.body if isinstance(n,ast.FunctionDef) and n.name=='scoring')
per_view=[node.value for node in ast.walk(scoring) if isinstance(node,ast.Assign)
          and any(ast.unparse(t)=='row[key]' for t in node.targets)]
check('view writer count',len(per_view),1)
check('view literal fields', [kw.arg for kw in per_view[0].keywords],
      ['C_eval','N6','S','W4','W2','W1','W3','S_action','S_abstain','other_totals'])
check('usability gate name', 'gate=r.items18.usability_gate(stats)' in material[37], True)
check('R4 same-pass handoff', 'accepted(out,seed,receipts[seed],pin)' in material[37],True)
shell=(here/'REQUEST_118_29B_01.sh').read_bytes()
check('request pinned',digest(shell),'874ae0802bbaf9bf883917dab6ec66f95fae21a5eb71fd3d839582b1c0a2039c')
py='\n'.join(shell.decode('ascii').splitlines()[3:-1])
def job(n,k):
    text=material[n].splitlines()[2 if n in (45,46) else 8]
    v=re.search(r'(?:^|; )'+k+r'=(/home/[\w.-]+/[\w.-]+)(?:;|$)',text)
    if not v:
        raise ValueError('unresolved base C%02d'%n)
    return v.group(1)
for i,name in [(45,'main118'),(46,'reader133')]:
    check('C%02d writer approved'%i,pins[i] in material[52],True)
    check('C%02d command'%i,material[i].splitlines()[3].startswith('echo '+name+' > "$J/BASELINE";'),True)
    check('C%02d choice target'%i,job(i,'J')==job(47,'J') and job(i,'J')+'/BASELINE'==const(py,'CHOICE'),True)
check('zero marker target',job(47,'V')==job(48,'J') and job(48,'J')+'/FINISHED_36'==const(py,'ZERO'),True)
check('marker condition','[ "$rt" = 0 ] && date -Is > "$J/FINISHED_36"' in material[48],True)
check('zero terminal separate','JOB_END lanes rc $r0 $r1' in material[48].splitlines()[88],True)
check('three distinct tests',all(tok in material[47].splitlines()[idx] for tok,idx in
     [('job.log',18),('TOTAL.json',19),('BASELINE',20)]),True)
print('No job, no data, no identity files. Documentation and static call structure only.')
