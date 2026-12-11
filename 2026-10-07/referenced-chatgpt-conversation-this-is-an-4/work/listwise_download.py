"""Resumable result retrieval only; no model computation on the local PC."""
from pathlib import Path
import sys,os,time
sys.stdout.reconfigure(encoding='utf-8');sys.path.insert(0,str(Path(__file__).parent/'ssh_deps'))
import paramiko
host=os.environ.pop('TASK_REMOTE_HOST');port=int(os.environ.pop('TASK_REMOTE_PORT'));secret=os.environ.pop('TASK_REMOTE_PASSWORD')
remote=sys.argv[1];local=Path(sys.argv[2]);local.parent.mkdir(parents=True,exist_ok=True)
for attempt in range(6):
    client=paramiko.SSHClient();client.load_host_keys(str(Path(__file__).parent/'known_hosts'));client.set_missing_host_key_policy(paramiko.RejectPolicy())
    try:
        client.connect(host,port=port,username='root',password=secret,allow_agent=False,look_for_keys=False,timeout=25)
        tr=client.get_transport();tr.set_keepalive(15);sftp=paramiko.SFTPClient.from_transport(tr,window_size=16*1024*1024,max_packet_size=65536);sftp.get_channel().settimeout(90)
        size=sftp.stat(remote).st_size;offset=local.stat().st_size if local.exists() else 0;assert offset<=size
        print('DOWNLOAD_RESUME',offset,size,flush=True)
        with sftp.open(remote,'rb') as src,local.open('ab' if offset else 'wb') as dst:
            src.seek(offset);src.prefetch(file_size=size,max_concurrent_requests=64);last=time.time()
            while offset<size:
                data=src.read(min(512*1024,size-offset));assert data;dst.write(data);offset+=len(data)
                if time.time()-last>15:print('DOWNLOADED_BYTES',offset,flush=True);last=time.time()
        assert local.stat().st_size==size;print('RESULT_DOWNLOAD_COMPLETE',size,flush=True);sftp.close();client.close();break
    except Exception as exc:
        print('DOWNLOAD_RETRY',attempt+1,type(exc).__name__,flush=True);client.close()
        if attempt==5:raise
        time.sleep(3)
del secret
