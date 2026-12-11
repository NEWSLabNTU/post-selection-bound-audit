import sys, pathlib, hashlib, json, re, difflib
sys.stdout.reconfigure(encoding='utf-8')
BASE=pathlib.Path(__file__).resolve().parent.parent
OUT=pathlib.Path(__file__).resolve().parent
LOG=OUT/'READ_FILES.json'
def read(name):
    p=(BASE/name).resolve()
    if not p.is_relative_to(BASE) or re.search(r'confirmation|sealed',p.name,re.I):
        raise ValueError('Excluded path: '+str(p))
    data=p.read_bytes()
    log=json.loads(LOG.read_text('utf-8')) if LOG.exists() else {}
    log[p.relative_to(BASE).as_posix()]={'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
    LOG.write_text(json.dumps(log,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return data.decode('utf-8-sig',errors='replace')
def show(name,pattern=None,start=1,end=100000):
    s=read(name)
    print('\nFILE '+name)
    for n,line in enumerate(s.splitlines(),1):
        if start<=n<=end and (pattern is None or re.search(pattern,line,re.I)):
            print(f'{n}: {line}')
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='read':
        for name in sys.argv[2:]: show(name)
    elif mode=='search':
        for name in sys.argv[3:]: show(name,sys.argv[2])
    elif mode=='range': show(sys.argv[2],start=int(sys.argv[3]),end=int(sys.argv[4]))
    elif mode=='diff':
        a,b=sys.argv[2:4]
        print(''.join(difflib.unified_diff(read(a).splitlines(True),read(b).splitlines(True),a,b)))
    elif mode=='json':
        obj=json.loads(read(sys.argv[2]))
        if len(sys.argv)==3: print('keys',list(obj))
        for key in sys.argv[3:]:
            v=obj
            for part in key.split('.'):
                v=v[int(part)] if isinstance(v,list) else v[part]
            print(key,json.dumps(v,ensure_ascii=False,indent=2))
    elif mode=='list':
        for name in sys.argv[2:]:
            for p in sorted((BASE/name).iterdir()):
                print(p.relative_to(BASE).as_posix()+('/' if p.is_dir() else ''))
