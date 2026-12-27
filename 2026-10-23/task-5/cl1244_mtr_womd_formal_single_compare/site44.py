"""CL1244. Read existing manifests and site prerequisites only. No model imports."""
from pathlib import Path as P
import sys,hashlib,json,shutil,subprocess,os
def sha(b):return hashlib.sha256(b).hexdigest()
def inspect(cfg):
    print('node',os.uname().nodename,flush=True)
    for nm in ['/usr/bin/python3','/home/thsxw/cl870_mtr_5090_short/venv/bin/python','/home/thsxw/mtr_formal_241/cl1138_gpu1/s08/rt08/runtime/bin/python'][:3 if cfg[0]['s']=='06' else 1]:
        p=P(nm)
        if not p.is_file():continue
        r=subprocess.run([nm,'-IB','-c','import numpy as np; print(np.__version__,np.__file__)'],stderr=subprocess.PIPE,stdout=subprocess.PIPE)
        print('PY',nm,sha(p.read_bytes()),r.returncode,r.stdout.decode().strip())
    for nm in ['/home/thsxw','/var/tmp']:
        print('free',nm,shutil.disk_usage(nm).free)
    print('load',os.getloadavg(),os.cpu_count(),shutil.which('tmux'))
    for z in cfg:
        for name in ('formal','certificate'):
            path=P(z[name]['root'])
            print('root',path,flush=True)
            for n,h in z[name]['pins'].items():
                if not (path/n).is_file(): print('MISSING',path/n,flush=True);continue
                content=(path/n).read_bytes()
                print('CHECK',z['s'],name,n,sha(content),'OK' if sha(content)==h else 'DIFF',flush=True)
                if sha(content)!=h:continue
                if n=='RUN_IDENTITY.json':
                    r=json.loads(content)
                    for t in [r['part_A'],r['part_B']] if 'merged_parts' in r else [r]:
                        print('MODEL',t.get('host'),t['model']['checkpoint'],t['input_sha256'],t['selection_sha256'])
                if n=='LEDGER.jsonl':
                    ix=list(map(json.loads,content.splitlines()))
                    missing=[]
                    for k,l in enumerate(ix):
                        fn='w/'+sha(l['window_id'].encode())[:24]+'.npz'
                        if fn!=l['file'] or not (path/fn).is_file():missing.append(k)
                    print('INDEX',len(ix),sum(i['n_actions'] for i in ix),'MISSING',len(missing),missing[:20],flush=True)
    print('END_SITE')
