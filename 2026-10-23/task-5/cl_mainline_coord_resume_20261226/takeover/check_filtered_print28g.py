from pathlib import Path
import json,sys,stat,os,hashlib
self=Path(__file__)
def check(label,seen,want=True):
    print(label,"observed",seen,"expected",want,flush=True)
    if seen!=want or type(seen)!=type(want):raise SystemExit(1)
def own():check("checker",hashlib.sha256(self.read_bytes()).hexdigest(),sys.argv[1])
own()
p=self.parent/'private_print28g_01'/'delivery'
def local(n):
    f=p/n
    s=f.lstat()
    check(n+' regular and single',stat.S_ISREG(s.st_mode) and s.st_nlink==1 and not f.is_symlink() and f.resolve()==f)
    b=f.read_bytes()
    d=json.loads(b)
    check(n+' canonical',json.dumps(d,separators=(',',':'),sort_keys=True,allow_nan=False).encode('ascii')==b)
    return d
m=local('missing_first.json')
check('notice keys',set(m)=={'missing','not_defined','suppressed','suppressed_count'})
o=local('overall.json')
a=local('additional.json')
check('overall shape',set(o)=={'models','n','pairs'})
check('additional shape',set(a)=={'table1','table2_children','table3_4','table3_arms'})
check('uncollected fields',set(m['not_defined'])=={'table3_arms.physical.by_layer.*.low','table3_arms.physical.by_layer.*.high','table3_4.ten.by_layer','table3_4.physical.by_layer'})
hidden=[]
valid=True
for mode in ('ten','physical'):
    for ix,r in a['table3_arms'][mode].get('by_layer',{}).items():
        cols={'low_n','high_n'}
        if r['low_n']<=4 or r['high_n']<=4:
            hidden.append([mode,int(ix)])
        else:
            cols.add('high_minus_low')
            if mode=='ten':cols.update(['low','high'])
        valid=valid and (set(r)==cols)
check('eligible keys by actual support',valid)
check('suppression coordinates and count',sorted(hidden)==sorted(m['suppressed']) and len(hidden)==m['suppressed_count'])
fields=dict(m['missing'])
def absent(d,prefix):
    if not isinstance(d,dict):return set()
    z=set()
    for k,item in d.items():
        kpath=prefix+'.'+k
        if item is None or k=='missing':z.add(kpath)
        if item=='positive-weight-strata':
            z.update(prefix+'.'+f for f in (['by_model','equal'] if prefix.startswith('table3_4.') else ['standardized_high_minus_low']))
        if isinstance(item,dict):z.update(absent(item,kpath))
    return z
seen=absent(a['table3_4'],'table3_4')|absent(a['table3_arms'],'table3_arms')
check('all visible missing fields covered',seen<=set(fields))
check('other missing notices only null tags on suppressed rows',all(
    any(k.startswith('table3_arms.'+mode+'.by_layer.'+str(ix)+'.') for mode,ix in hidden)
    and k.endswith(('.point','.A95')) and fields[k] in ('invalid-draws','point-null') for k in set(fields)-seen))
own()
