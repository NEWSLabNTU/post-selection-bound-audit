"""Durable server-side acquisition of approved sources, then CPU preparation."""
import os,sys,json,time,hashlib,urllib.request,concurrent.futures,zipfile,shutil,subprocess,tarfile
from pathlib import Path
O=Path('/root/autodl-tmp/autobot_prepare_v1')
def status(stage,**kw):
    v=dict(stage=stage,utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),**kw)
    p=O/'STATUS.json';q=p.with_suffix('.tmp');q.write_text(json.dumps(v,indent=2));q.replace(p)
    print(json.dumps(v),flush=True)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8<<20),b''):h.update(b)
    return h.hexdigest()
def environment():
    expected=json.loads((O/'source/ENV_EXPECTED.json').read_text())
    target=O/'archive/certified_environment_direct.tar.gz'
    env=dict(os.environ,SSH_ASKPASS=str(O/'code/read_pass.sh'),SSH_ASKPASS_REQUIRE='force',DISPLAY=':autobot')
    cmd=['setsid','scp','-P','48329','-o','BatchMode=no','-o','ConnectTimeout=30','-o','StrictHostKeyChecking=yes','-o','UserKnownHostsFile='+str(O/'source/known_hosts'),'-o','PreferredAuthentications=password','-o','PubkeyAuthentication=no','-o','NumberOfPasswordPrompts=1','root@connect.bjb1.seetacloud.com:/root/autodl-tmp/autobot_prepare_v1_export/certified_environment.tar.gz',str(target)]
    with (O/'logs/environment_direct.log').open('a') as f:subprocess.run(cmd,env=env,stdout=f,stderr=f,check=True)
    assert target.stat().st_size==expected['bytes'] and sha(target)==expected['sha256']
    assert not Path('/root/miniconda3/envs/autobot_v1').exists()
    assert not Path('/root/autodl-tmp/autobot_cert_v1').exists()
    with tarfile.open(target) as t:
        for m in t:
            p=Path(m.name);assert '..' not in p.parts
            assert m.name.startswith(('root/miniconda3/envs/autobot_v1','root/autodl-tmp/autobot_cert_v1'))
    subprocess.run(['nice','-n','19','tar','-xzf',str(target),'-C','/'],check=True)
    (O/'ENVIRONMENT_RECEIPT.json').write_text(json.dumps(expected,indent=2))
    return 'certified environment verified'
def mini():
    meta=json.loads((O/'source/OFFICIAL_MINI_CATALOG.json').read_text());url=meta['url'];size=meta['archive_bytes'];etag=meta['ETag']
    req=urllib.request.Request(url,method='HEAD')
    with urllib.request.urlopen(req,timeout=40) as r:
        assert int(r.headers['Content-Length'])==size and r.headers['ETag']==etag
    p=O/'archive/official_nuplan-v1.1_mini.zip.part';finished=O/'archive/official_nuplan-v1.1_mini.zip'
    chunk=16<<20;todo=list(range(0,size,chunk));donefile=O/'logs/mini_download_chunks.json'
    completed=set(json.loads(donefile.read_text())) if donefile.exists() else set()
    fd=os.open(p,os.O_CREAT|os.O_RDWR,0o600);os.ftruncate(fd,size)
    def fetch(start):
        end=min(size,start+chunk)-1
        for attempt in range(5):
            try:
                q=urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}','If-Match':etag})
                with urllib.request.urlopen(q,timeout=180) as r:
                    assert r.status==206 and r.headers.get('ETag')==etag
                    assert r.headers['Content-Range']==f'bytes {start}-{end}/{size}'
                    data=r.read();assert len(data)==end-start+1
                at=0
                while at<len(data):at+=os.pwrite(fd,data[at:],start+at)
                return start
            except Exception:
                if attempt==4:raise
                time.sleep(2**attempt)
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            futures=[pool.submit(fetch,x) for x in todo if x not in completed]
            for f in concurrent.futures.as_completed(futures):
                completed.add(f.result());donefile.write_text(json.dumps(sorted(completed)))
                if len(completed)%10==0: print('OFFICIAL_MINI_DOWNLOAD',len(completed),len(todo),flush=True)
        os.fsync(fd)
    finally:os.close(fd)
    assert len(completed)==len(todo);p.replace(finished)
    local=json.loads((O/'manifests/FILES.json').read_text());dbs={Path(r['relative_path']).name:r for r in local['files'] if r['kind']=='mini_db'}
    receipts=[]
    with zipfile.ZipFile(finished) as z:
        members={Path(i.filename).name:i for i in z.infolist() if i.filename.endswith('.db')}
        assert set(members)==set(dbs) and len(dbs)==64
        for name,r in sorted(dbs.items()):
            target=O/'raw'/r['relative_path'];target.parent.mkdir(parents=True,exist_ok=True)
            temp=target.with_suffix('.official.part');h=hashlib.sha256()
            with z.open(members[name]) as src,temp.open('wb') as dst:
                for b in iter(lambda:src.read(8<<20),b''):h.update(b);dst.write(b)
            assert temp.stat().st_size==r['bytes'] and h.hexdigest()==r['sha256'],name
            temp.replace(target);receipts.append(dict(relative_path=r['relative_path'],sha256=r['sha256'],bytes=r['bytes']))
            print('OFFICIAL_DB_HASH_OK',len(receipts),64,name,flush=True)
    for r in local['files']:
        if r['kind']!='map':continue
        dest=O/'raw'/r['relative_path'];rel=Path(r['relative_path']).relative_to('maps');src=Path('/root/autodl-tmp/confirmation_assets_v1/maps')/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        if r['bytes']==0:dest.write_bytes(b'')
        else:
            if src.is_file() and src.stat().st_size==r['bytes'] and sha(src)==r['sha256']:
                shutil.copyfile(src,dest)
            else:
                env=dict(os.environ,SSH_ASKPASS=str(O/'code/read_pass.sh'),SSH_ASKPASS_REQUIRE='force',DISPLAY=':autobot')
                cmd=['setsid','scp','-P','48329','-o','BatchMode=no','-o','StrictHostKeyChecking=yes','-o','UserKnownHostsFile='+str(O/'source/known_hosts'),'-o','PreferredAuthentications=password','-o','PubkeyAuthentication=no','-o','NumberOfPasswordPrompts=1','root@connect.bjb1.seetacloud.com:/root/autodl-tmp/wf_risk_cd_gpu_v3/inputs/maps/'+str(rel),str(dest)]
                subprocess.run(cmd,env=env,check=True)
                assert dest.stat().st_size==r['bytes'] and sha(dest)==r['sha256'],'map differs from local reference'
        assert sha(dest)==r['sha256'];receipts.append(dict(relative_path=r['relative_path'],sha256=r['sha256'],bytes=r['bytes']))
    (O/'RAW_RECEIPTS.json').write_text(json.dumps(dict(official_url=url,etag=etag,local_hashes_all_match=True,files=receipts),indent=1))
    return '64 DB and maps match local hashes'
try:
    status('acquiring_approved_mini_and_environment')
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        futures=[pool.submit(environment),pool.submit(mini)]
        for f in concurrent.futures.as_completed(futures):print('ACQUIRED',f.result(),flush=True)
    os.environ.pop('TASK_SOURCE_PASSWORD',None)
    status('starting_mini_certification_and_CPU_conversion')
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='20261013',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
    with (O/'logs/prepare_mini.log').open('a') as log:
        subprocess.run(['/root/miniconda3/envs/autobot_v1/bin/python','-B',str(O/'code/prepare_mini.py')],env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
    status('CPU_PREPARATION_COMPLETE',training_started=False,quality_data_downloaded=False,sealed_access=False)
except Exception as e:
    status('BLOCKED',error=type(e).__name__+': '+str(e)[:600],training_started=False)
    raise
