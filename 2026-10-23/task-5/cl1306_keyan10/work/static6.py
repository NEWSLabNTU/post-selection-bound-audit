from context6 import *
import ast,symtable,builtins,difflib
from collections import Counter
def parsed(p):
 s=p.read_text('utf-8-sig')
 a=ast.parse(s)
 tree=symtable.symtable(s,str(p),'exec')
 names=set(tree.get_identifiers())|set(dir(builtins))|{'__file__','__name__'}
 def req(t):return {x.get_name() for x in t.get_symbols() if x.is_referenced() and x.is_global()}|set().union(*(req(c)for c in t.get_children()))
 return len([x for x in ast.walk(a) if isinstance(x,(ast.FunctionDef,ast.ClassDef))]),','.join(sorted(req(tree)-names))
def routes():
 # Path placement only. Do not load, install, or supply a real root or permission.
 items=[('relative_to_T5_equivalent','PC_source','sha256','relation')]
 def one(p,slot):
    parsed(p)
    items.append((str(slot.relative_to(T)).replace('\\','/'),str(p.relative_to(T)),sha(p),'PC source only'))
 for code in ['OB76','OB85','J73','J64','J75']:
    p=identify(code);one(p,reader/'cl1257_main'/p.name)
 for p in [identify('OB77'), reader/'cl1084_g/candidate/ledger.py',reader/'cl1114_h/policies/policies.py',reader/'cl1114_h/projection/projected.py',identify('OB32'),identify('OB32').with_name('core.py')]:one(p,p)
 entry=reader/'cl1257_main/main_candidate_r3.py'
 H=entry.parents[1]/'cl1114_h'
 assert H==reader/'cl1114_h' and H.parents[2]==T
 assert (reader/'cl1084_g').parents[1]/'s12/records/cl885_candidate_and_A/candidate/dev35'==dev
 assert (H/'policies/policies.py').parents[4]==T
 src=ast.parse(identify('J75').read_text('utf8'))
 names=next(ast.literal_eval(x.iter) for x in ast.walk(src) if isinstance(x,ast.For)and x.lineno==26)
 m={l[66:]:l[:64] for l in dev.with_suffix('.tar.sha256').read_text('utf8').splitlines()}
 for k in names:
    p=dev/k
    assert sha(p)==m[k],k
    one(p,p)
 tab('readers/NDP_PATHS.tsv',items)
 print('NDP',len(items)-1,len(names))
def pc():
 status=[('candidate','sha256','functions_and_classes','unresolved_free_names','check')]
 for where in ('dense','wayformer','readers','nuplan','auto'):
    for p in sorted((R/where).rglob('*.py')):
        n,f=parsed(p)
        status.append((str(p.relative_to(R)),sha(p),n,f,'parse only'))
        if f:print('free',p.name,f)
 (R/'STATIC.tsv').write_text('\n'.join('\t'.join(map(str,v))for v in status)+'\n',encoding='utf8')
 print('PC',len(status)-1)
def inventory():
 files=readtsv(identify('NU01'))
 assert len(files)==len(set(x['relative_to_code']for x in files))==39
 assert sum(x['phase_required']=='yes'for x in files)==38
 names=['relative_to_code\tphase_required\tsha256\tprevious_sha256\tcandidate_on_PC']
 for x in files:
    p=Path(x['candidate_on_PC']);assert sha(p)==x['sha256']
    parsed(p)
    names.append('\t'.join(x[f]for f in names[0].split('\t')))
    if x['relative_to_code']=='apply_session.py':assert p==identify('UU20')
 out('nuplan/TREE.tsv','\n'.join(names)+'\n')
def archive():
 matches=[]
 for row in readtsv(identify('OB08')):
    p=Path(row['absolute_path'])
    assert sha(p)==row['sha256'] and p.stat().st_size==int(row['bytes'])
    if p.suffix=='.md':
        txt=p.with_name('CLAIMS_'+p.stem+'.txt').read_text('utf-8-sig')
        assert sha(p) in txt and txt.rstrip().endswith('RESULT: PASS')
        matches.append(p.name)
 print('prior pass',matches)
for x,r,n in zip(readtsv(identify("OB45")),('OB20','OB31','OB22'),(53,1,1)):
 t=row(r,n)
 assert x['checkpoint']in t and x['ckpt_sha']in t and 'epoch=150' in t
assert sha(identify('N02')) in row('OB81',17)
assert sha(identify('MM01')) in row('MM02',8)
assert sha(identify('A54'))==row('H16',4)
for k in ['OB87','OB88','OB89','OB90','OB91']:
 assert not any(re.search(r'fsum\(|min\((?:s|scores?|p)\)|\.min\(\)>=0|sum\(\)-1',l)for l in doc(k))
archive()
if not (R/'readers/NDP_PATHS.tsv').exists(): routes()
if not (R/'nuplan/TREE.tsv').exists():inventory()
f=R/'readers/LINKS.tsv'
lst=f.read_text("utf8")
for row in readtsv(f):
 p=R/'readers'/(row['module']+'.py')
 if row['module']=='cl298_core':
    lst=lst.replace(row['candidate'],sha(p)).replace('\tcomplete\t'+sha(p),'\tprivate F correction vectors for frozen C\t'+sha(p))
 else:assert sha(p)==row['candidate']
f.write_text(lst,encoding='utf8')
diff=[]
for old,newer in [('DB01','OB87'),('DB02','OB88'),('DB03','OB89'),('DB06','OB91'),('DB04','OB92')]:
 diff.extend(difflib.unified_diff(doc(old),doc(newer),old,newer,lineterm=''))
(R/'dense/SCORES.diff').write_text('\n'.join(diff)+'\n',encoding='utf8')
pc()
