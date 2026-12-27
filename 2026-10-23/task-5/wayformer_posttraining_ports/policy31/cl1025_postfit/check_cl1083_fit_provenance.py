"""CL1083 provenance check: intended label-free entry before configuration is generated."""
import ast,datetime,inspect,io,json,os,shutil,sys
from pathlib import Path
import d2_b_entry as E
import d2_compare as CMP
import generate_cl1078_formal_config as G

def checks(own,keys,cutoff):
    mf=own/'MANIFEST.json'
    man=json.loads(mf.read_bytes())
    errors=[]
    rows=[]
    for k in keys:
        p=E.within(own/k,own,k)
        obs=E.digest(p); expected=man[k]['sha256']
        fs=p.stat()
        ok=obs==expected and fs.st_size==man[k]['bytes'] and (cutoff is None or fs.st_mtime_ns<=cutoff)
        rows.append(dict(path=k,expected=expected,observed=obs,mtime_ns=fs.st_mtime_ns,mtime=datetime.datetime.fromtimestamp(fs.st_mtime).astimezone().isoformat(),pass_=ok))
        if not ok:errors.append(k)
    return mf,rows,errors

def main():
    from datetime import datetime,timezone
    own=E.FORMAL/'fits'/'own_base'
    keys=('report_P7.json',*E.KEYS[5:])
    assert len(keys)==13
    ex=E.HOME/'wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json'
    exitdoc=json.loads(ex.read_bytes())
    end=datetime.fromisoformat(exitdoc['ended_at'])
    assert exitdoc['returncode']==0 and end.tzinfo is not None
    cutoff=((end.astimezone(timezone.utc).replace(microsecond=0)-datetime(1970,1,1,tzinfo=timezone.utc)).days*86400
          +(end.astimezone(timezone.utc).replace(microsecond=0)-datetime(1970,1,1,tzinfo=timezone.utc)).seconds)*10**9+end.microsecond*1000
    mf,rows,errors=checks(own,keys,cutoff)
    print('CL1083_F9_MANIFEST',json.dumps(dict(path=str(mf),sha256=E.digest(mf),mtime_ns=mf.stat().st_mtime_ns,
          mtime=datetime.fromtimestamp(mf.stat().st_mtime).astimezone().isoformat(),
          exit_rc=exitdoc['returncode'],exit_ended_at=exitdoc['ended_at'],exit_sha256=E.digest(ex))),flush=True)
    for row in rows:print('CL1083_F9_ITEM',json.dumps(row,sort_keys=True),flush=True)
    if errors:raise ValueError('CL1083 fit output provenance mismatch: '+str(errors))
    d=E.BASE/'standin_f9'
    d.mkdir()
    (d/'SYNTHETIC_ONLY.txt').write_text('One P7 summary value deliberately changed for provenance testing. No production label arrays.\n')
    shutil.copyfile(mf,d/'MANIFEST.json')
    for k in keys:
        if k=='report_P7.json':continue
        (d/k).parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(own/k,d/k)
    v=json.loads((own/'report_P7.json').read_bytes())
    before=CMP.reference_points(v)
    a,pol,_,q=CMP.THETA[0]; system=CMP.SYS_S[0]
    v['policies'][pol]['per_system'][system][q]['value']=before[(a,system)]+1.0
    after=CMP.reference_points(v)
    assert before[(a,'mean')]==after[(a,'mean')] and after[(a,system)]!=before[(a,system)] and len(after)==16
    (d/'report_P7.json').write_text(json.dumps(v,sort_keys=True),encoding='utf8')
    _,_,bad=checks(d,keys,None)
    assert bad==['report_P7.json'],bad
    print('CL1083_F9_NEGATIVE_REFUSED before_config changed_finite_system_point=1',flush=True)
    G.generate(E.BASE/'FORMAL_CONFIG.json')
    f10()

def f10():
    sys.path.insert(0,str(E.RUNTIME))
    import policy31.core as U
    import policy31.variants_v12.core as V
    import policy31.cl1012_r1.report_r4 as R
    mf=E.RUNTIME/'RUNTIME_SHA256.txt'
    E.checked(mf,G.RUNTIME_SHA,'runtime manifest')
    man={n:h for h,n in (x.split('  ',1) for x in mf.read_text(encoding='utf8').splitlines())}
    for mod in (U,V,R):
        p=E.within(Path(mod.__file__),E.RUNTIME,'source')
        E.checked(p,man[p.relative_to(E.RUNTIME).as_posix()],mod.__name__)
        print('CL1083_F10_SOURCE',mod.__name__,p,E.digest(p),'lines',len(p.read_bytes().splitlines()),flush=True)
    for k in ('agg3','components'):
        o,uu,vv=getattr(R,k),getattr(U,k),getattr(V,k)
        print('CL1083_F10_BIND',k,'reporter_is_upper',o is uu,'upper_is_variant',uu is vv,
              'reporter_file',inspect.getsourcefile(o),'reporter_line',inspect.getsourcelines(o)[1],
              'variant_file',inspect.getsourcefile(vv),'variant_line',inspect.getsourcelines(vv)[1],flush=True)
    rp=Path(R.__file__); fp=E.RUNTIME/'policy31/cl1012_r1/run_pipeline_r4.py'
    E.checked(fp,man[fp.relative_to(E.RUNTIME).as_posix()],'fit pipeline')
    for path,selector in [(rp,lambda n:isinstance(n,ast.ImportFrom) and n.level==2 and n.module=='core'),
                          (fp,lambda n:(isinstance(n,ast.FunctionDef) and n.name=='jdump') or (isinstance(n,ast.ImportFrom) and n.level==2 and n.module=='variants_v12'))]:
        src=path.read_text(encoding='utf8')
        for node in ast.parse(src).body:
            if selector(node):
                ln=node.lineno; end=ln if isinstance(node,ast.FunctionDef) else node.end_lineno
                for i in range(ln,end+1):print('CL1083_F10_LINE',str(path),i,src.splitlines()[i-1],flush=True)

if __name__=='__main__':main()

