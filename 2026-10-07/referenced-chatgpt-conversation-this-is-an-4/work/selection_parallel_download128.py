from pathlib import Path
import os,sys,time,json,hashlib,concurrent.futures,threading
sys.stdout.reconfigure(encoding='utf-8');sys.path.insert(0,str(Path(__file__).parent/'ssh_deps'))
import paramiko
host=os.environ.pop('TASK_REMOTE_HOST');port=int(os.environ.pop('TASK_REMOTE_PORT'));secret=os.environ.pop('TASK_REMOTE_PASSWORD')
remote=sys.argv[1];dest=Path(sys.argv[2]);manifest=json.loads(Path(sys.argv[3]).read_text());size=manifest['bytes'];expected=manifest['sha256']
count=128;step=(size+count-1)//count;parts=[dest.with_suffix(dest.suffix+'.chunk128.'+str(i)) for i in range(count)];lock=threading.Lock();progress={};auth_lock=threading.Semaphore(4)
def run(i):
    start=i*step;end=min(start+step,size);q=parts[i]
    if q.exists() and q.stat().st_size==end-start:return
    for attempt in range(5):
        client=paramiko.SSHClient();client.load_host_keys(str(Path(__file__).parent/'known_hosts'));client.set_missing_host_key_policy(paramiko.RejectPolicy())
        try:
            with auth_lock:client.connect(host,port=port,username='root',password=secret,allow_agent=False,look_for_keys=False,timeout=25,auth_timeout=40,banner_timeout=40)
            tr=client.get_transport();tr.set_keepalive(15);sftp=paramiko.SFTPClient.from_transport(tr,window_size=16*1024*1024,max_packet_size=65536);sftp.get_channel().settimeout(90)
            assert sftp.stat(remote).st_size==size;done=q.stat().st_size if q.exists() else 0;assert done<=end-start
            with sftp.open(remote,'rb') as src,q.open('ab' if done else 'wb') as dst:
                src.seek(start+done);src.prefetch(file_size=end,max_concurrent_requests=32)
                while done<end-start:
                    data=src.read(min(512*1024,end-start-done));assert data;dst.write(data);done+=len(data)
                    with lock:progress[i]=done
            sftp.close();client.close();assert done==end-start;return
        except Exception as exc:
            client.close();print('PART_RETRY',i,attempt,type(exc).__name__,flush=True)
            if attempt==4:raise
            time.sleep(3)
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
    futures=[pool.submit(run,i) for i in range(count)]
    while not all(f.done() for f in futures):
        time.sleep(10)
        with lock:print('TOTAL_DOWNLOADED',sum(progress.values()),'OF',size,flush=True)
    for f in futures:f.result()
with dest.open('wb') as out:
    for q in parts:
        with q.open('rb') as src:
            while data:=src.read(1024*1024):out.write(data)
assert dest.stat().st_size==size
archive_hash=hashlib.sha256()
with dest.open('rb') as source:
    while block:=source.read(4*1024*1024):archive_hash.update(block)
assert archive_hash.hexdigest()==expected
print('PARALLEL_ARCHIVE_SHA256_VERIFIED',size,flush=True)
del secret
