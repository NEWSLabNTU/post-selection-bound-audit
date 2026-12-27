set -e
R=/home/thsxw/cl131/cl1005_multiobj/heldout
cd "$R/v2"
. ./env.sh
nice -n 19 python -I -B - "$R" <<'PY'
import sys,os,runpy,zipfile,json,io,contextlib,re
R=sys.argv[1]
sys.path.insert(0,R+'/v2')
import ho_common as U
# Capture the original report locally via stdout, with no remote file creation.
report=[]
U.put_json=lambda path,obj: report.append(obj)
for k in ['a2','b2','c2','d2','e3','logs']:
    run=R+'/reh/'+k
    paths=[run] if k!='logs' else [R+'/prelabel', R+'/cfg',R+'/standin/reference.log',R+'/standin/Q4.json']+[R+'/reh/'+x+'_launch' for x in ('a','b','c','d','e','a2','b2','c2','d2','e3')]
    assert all(os.path.exists(p) for p in paths)
    args=[run,'stdout']+([R+'/reh/a2'] if k in ['c2','d2','e3'] else []) if k!='logs' else ['--names','stdout']+paths
    for version in ['check_run.py','check_run_2.py']:
        path=R+'/reh_code/'+version
        sys.argv=[path,R+'/v2',R+'/cfg/prelabel_a1.json']+args
        report.clear()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(path)
        except SystemExit as ex:
            rc=ex.code
        obj,=report
        print(k,version,rc,json.dumps(obj),flush=True)
        strict=version=='check_run.py'
        if strict:
            g={}
            exec(open(path).read().split('res, info = {}, {}')[0],g)
            tok=g['tokens']()
            dates=tok['date']
            expected=obj['info']['counts' if k=='logs' else 'names']['date']
            hits=0
            valid=True
            if expected:
                for p in g['walk'](paths):
                    blobs=[('file',open(p,'rb').read()),('basename',os.path.basename(p).encode())]
                    if zipfile.is_zipfile(p):
                        with zipfile.ZipFile(p) as z:
                            blobs.extend((n,z.read(n)) for n in z.namelist())
                    for name,b in blobs:
                        for t in dates:
                            for x in [t,t.replace(b'-',b'.'),t.replace(b'-',b'')]:
                                i=b.find(x)
                                hits+=int(i>=0)
                                while i>=0:
                                    l=i>0 and b[i-1:i].isdigit()
                                    r=b[i+len(x):i+len(x)+1].isdigit()
                                    print('HIT',os.path.relpath(p,R),name,i,'digit' if l else 'non-digit','digit' if r else 'non-digit',flush=True)
                                    valid=valid and l and r and len(x)==8
                                    i=b.find(x,i+1)
            assert hits==expected and valid
            assert all(v or (expected and key.startswith('Q-10 no name')) for key,v in obj['results'].items())
        else:
            assert rc==0 and obj['pass']
            if k=='a2':
                g={}
                exec(open(path).read().split('res, info = {}, {}')[0],g)
                for sep in [b'-',b'.',b'']:
                    n=sum(g['found']('date',dates,b'run_'+t.replace(b'-',sep)+b'_x')==1 for t in dates)
                    print('PLANTED',len(sep),repr(sep),n,len(dates),flush=True)
                    assert n==len(dates)
    if k!='logs':
        E=[json.loads(s) for s in open(run+'/root/run/EVENTS.jsonl')]
        print(k,[e for e in E if e['event'] in ('check_registered','check_donor_ratio','child_failed','all_action_errors','optional_failure','child_restart')])
        print(k,sorted(set(e['event'] for e in E)))
        print(k,'main exists',os.path.exists(run+'/root/RESULTS_MAIN.json'))
PY
