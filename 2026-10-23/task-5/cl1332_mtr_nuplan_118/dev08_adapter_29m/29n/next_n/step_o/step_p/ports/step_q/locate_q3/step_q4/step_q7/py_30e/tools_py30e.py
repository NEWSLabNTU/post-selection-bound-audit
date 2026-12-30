from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    import importlib.util,shutil
    log('local operator python',sys.version,'tool context only')
    for name in ('zstandard','zstd','pyzstd','backports','compression','libarchive','conda_package_handling','conda_package_streaming','indexed_zstd'):
        log('optional reader',name,importlib.util.find_spec(name),'expected discovery only')
    for name in ('zstd.exe','tar.exe','7z.exe','libzstd.dll','zstd.dll','libarchive.dll'):
        log('optional local tool',name,shutil.which(name),'expected discovery only')
    rec=pin(T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json','a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf')
    prior=json.loads(rec)
    log('original python and alias',prior.get('host'),prior.get('runtime',{}).get('python'),prior.get('alias'))
    src=pin(T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py','ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c').decode()
    for i,r in enumerate(src.splitlines(),1):
        if i<25 or 44<=i<=58:log('release',i,r)
    log('SCOPE no program launch or package import. This is only an inventory of support for the named format.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
