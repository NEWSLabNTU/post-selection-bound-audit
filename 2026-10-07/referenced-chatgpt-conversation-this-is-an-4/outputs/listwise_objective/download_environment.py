"""Parallel byte ranges of immutable official wheels, SHA256 checked before install."""
from pathlib import Path
import urllib.request,json,hashlib,time,concurrent.futures,threading,subprocess,sys
root=Path(__file__).absolute().parent;wheels=root/'wheels';wheels.mkdir(exist_ok=True)
items=json.loads((root/'download_plan.json').read_text())['install'];tasks=[];expected={};progress={};lock=threading.Lock()
for item in items:
    info=item['download_info'];url=info['url'];name=urllib.parse.unquote(url.rsplit('/',1)[-1]);archive=info['archive_info'];h=archive.get('hashes',{}).get('sha256') or archive.get('hash','').removeprefix('sha256=');assert len(h)==64;q=wheels/name
    if q.exists() and hashlib.sha256(q.read_bytes()).hexdigest()==h:continue
    with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':'bytes=0-1023','User-Agent':'pip/22.3.1'}),timeout=60) as response:
        assert response.status==206,'Server does not support ranges';size=int(response.headers['Content-Range'].split('/')[-1]);assert len(response.read())==min(1024,size)
    partial=q.with_suffix(q.suffix+'.partial')
    with partial.open('wb') as f:f.truncate(size)
    expected[q]=(h,size,partial);progress[name]=0
    for start in range(0,size,4*1024*1024):tasks.append((url,partial,start,min(start+4*1024*1024,size)-1,name))
print('PARALLEL_DOWNLOAD_TASKS',len(tasks),'bytes',sum(v[1] for v in expected.values()),flush=True)
def download(t):
    url,q,start,end,name=t
    for retry in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}','User-Agent':'pip/22.3.1'}),timeout=90) as r:
                assert r.status==206;data=r.read();assert len(data)==end-start+1
            with q.open('r+b') as f:f.seek(start);f.write(data)
            with lock:progress[name]+=len(data)
            return
        except Exception:
            if retry==4:raise
            time.sleep(2)
with concurrent.futures.ThreadPoolExecutor(max_workers=32) as pool:
    futures=[pool.submit(download,t) for t in tasks];last=time.time()
    for fut in concurrent.futures.as_completed(futures):
        fut.result()
        if time.time()-last>20:print('DOWNLOADED_BYTES',sum(progress.values()),flush=True);last=time.time()
for q,(h,size,part) in expected.items():
    assert part.stat().st_size==size and hashlib.sha256(part.read_bytes()).hexdigest()==h
    part.replace(q)
print('ALL_WHEELS_SHA256_VERIFIED',flush=True)
subprocess.run([sys.executable,'-m','pip','install','--no-index','--find-links',str(wheels),'torch==2.7.1','numpy==2.0.2','scipy'],check=True)
print('TORCH_ENVIRONMENT_READY',flush=True)
