"""Pure software inputs. No read-through to a path referenced by a module."""
from pathlib import Path
from hashlib import sha256
import ast,json,re,sys
D=Path(__file__).resolve().parent
T=D.parents[9]
TABLE='e359d91a6491a771987715943f253edc68b5ed003fb8068a581c2a4d552a1df1'
EXPECTED='3460a04a8e3216a378ed43d2bc7f1d4db132ef9073d1b482d09b8d5a89457bde'
STEM=D.parents[5].relative_to(T).as_posix()
def eq(label,x,y):
    print(label,'observed=',x,'expected=',y,flush=True)
    if x!=y or type(x)!=type(y):raise ValueError(label)
def sha(b):return sha256(b).hexdigest()
def software():
    tab=(D/'variant'/'SOFTWARE.tsv').read_bytes()
    eq('manifest',sha(tab),TABLE)
    rows=[]
    for line in tab.decode('ascii').splitlines():
        path,num,h=line.split('\t')
        if not (re.fullmatch(r'[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+',path)
                and not set(path.split('/'))&{'.','..'} and num.isdecimal()
                and re.fullmatch('[a-f0-9]{64}',h)):
            raise ValueError('table')
        variants={'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py': 'fit_n_r3.py', 'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py': 'f029.py', 'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py': 'job29r2.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py': 'link_n.py', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py': 'launch_dense.py', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/read_joint.py': 'read_joint.py', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/basis.json': 'basis.json', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py': 'meter_r3.py', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py': 'batch_n.py'}
        overlay=('cl1329_keyan11/primary_29a/block_29g/reduce_29g.py', 'cl1329_keyan11/primary_29a/p12_29h/band_k.py', 'cl1329_keyan11/primary_29a/p12_29h/bound30p.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py', 'cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py', 'cl1329_keyan11/primary_29a/p12_29h/paired_h.py', 'cl1329_keyan11/primary_29a/p12_29h/paired_pool.py', 'cl1329_keyan11/primary_29a/p12_29h/parts_30p.py', 'cl1329_keyan11/primary_29a/p12_29h/pool_parts.py', 'cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py', 'cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py', 'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py', 'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py')
        p=D/'variant'/variants[path] if path in variants else (T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6/DT2/t5'/path if path in overlay else T/path)
        if not(p.suffix=='.py' or (path=='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/basis.json' and p==D/'variant'/'basis.json')):
            raise ValueError('type')
        if p.resolve(strict=True)!=p or not p.is_file(): raise ValueError('ordinary')
        b=p.read_bytes()
        eq('row %02d '%(len(rows)+1)+p.name,(len(b),sha(b)),(int(num),h))
        rows.append((path,b))
    eq('files',len(rows),61)
    eq('distinct',len({k.casefold() for k,b in rows}),61)
    eq('sum',sum(len(b) for k,b in rows),487368)
    eq('entry',sha(dict(rows)[STEM+'/launch_dense.py']),EXPECTED)
    return rows
def inventory():
    rows=software()
    pins={k:sha(b) for k,b in rows}
    py={k:ast.parse(b,k,feature_version=(3,10)) for k,b in rows if k.endswith('.py')}
    eq('CPython 3.10 grammar',len(py),60)
    ext=set()
    for k,tree in py.items():
        name=Path(k).name
        for v in ast.walk(tree):
            for w in ast.iter_child_nodes(v):w.parent=v
        for v in ast.walk(tree):
            if not isinstance(v,(ast.Import,ast.ImportFrom,ast.Call)):continue
            fn=None
            parent=v.parent
            while parent and not isinstance(parent,ast.Module):
                if isinstance(parent,(ast.FunctionDef,ast.AsyncFunctionDef)):
                    fn=parent.name
                    break
                parent=parent.parent
            if isinstance(v,(ast.Import,ast.ImportFrom)):
                mods=[s.name for s in v.names] if isinstance(v,ast.Import) else [v.module or '']
                ext.update(m.split('.')[0] for m in mods)
                if fn:print('local import',name,fn,v.lineno,','.join(mods))
            elif fn:
                verb=ast.unparse(v.func).rsplit('.',1)[-1]
                if verb in ('read_bytes','read_text','open','load_module','import_module','exec','eval','__import__','spec_from_file_location','glob','iterdir','listdir','loadtxt','load','run_path','CDLL','memmap','add_dll_directory','scandir','get_data','pinned','verify','source'):
                    print('function access',name,fn,v.lineno,verb)
        if name in ('launch_dense.py','anchor_n.py','dense_m.py','read_joint.py'):
            literals=[v.value for v in ast.walk(tree) if isinstance(v,ast.Constant) and type(v.value) is str]
            print('log protection',name,'absolute locators',any(x.startswith('/') for x in literals),
                  'embedded identity',any(re.fullmatch('[a-f0-9]{64}',x) for x in literals))
    print('imports outside file stems and stdlib',sorted(ext-{Path(k).stem for k in py}-sys.stdlib_module_names))
    basis=json.loads(next(b for k,b in rows if k.endswith('.json')))
    for name in 'link fit supervisor measure meter fields job consumer reader primitive r9 anchor'.split():
        key,h=basis[name]
        eq('engine '+name,pins.get(key)==h,True)
    d=json.loads((D.parents[4]/'order.json').read_bytes())
    calls=(T/d['C6304'][0]).read_bytes()
    eq('call agreement',sha(calls),d['C6304'][1])
    pairs=re.findall(r'(?m)^([0-9a-f]{64})  (\S+\.py)\s*$',calls.decode())
    eq('calls software records',len(pairs),12)
    for h,p in pairs:
        print('call agreement',Path(p).name,'present' if p in pins else 'outside-61')
        if p in pins:eq('exact '+Path(p).name,pins[p]==h,True)
    eq('no additional deployment in 61',set(Path(p).name for h,p in pairs if p not in pins),
       {'run_approved.py','foreground_29n.py','joint_budget.py','runtime_n.py','single_r3.py'})
    print('STATIC INVENTORY COMPLETE. Review function reachability separately. No module or runtime called.')
if __name__=='__main__':inventory()
