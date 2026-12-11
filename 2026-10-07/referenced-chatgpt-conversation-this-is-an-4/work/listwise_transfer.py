import os,sys,time,json
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8');sys.path.insert(0,str(Path(__file__).parent/'ssh_deps'))
import paramiko
host=os.environ.pop('TASK_REMOTE_HOST');port=int(os.environ.pop('TASK_REMOTE_PORT'));secret=os.environ.pop('TASK_REMOTE_PASSWORD')
local=Path(sys.argv[1]);remote=sys.argv[2];size=local.stat().st_size
for attempt in range(6):
    client=paramiko.SSHClient();client.load_host_keys(str(Path(__file__).parent/'known_hosts'));client.set_missing_host_key_policy(paramiko.RejectPolicy())
    try:
        client.connect(host,port=port,username='root',password=secret,allow_agent=False,look_for_keys=False,timeout=25);tr=client.get_transport();tr.set_keepalive(15)
        sftp=paramiko.SFTPClient.from_transport(tr,window_size=16*1024*1024,max_packet_size=65536);sftp.get_channel().settimeout(90)
        try:offset=sftp.stat(remote).st_size
        except FileNotFoundError:offset=0
        assert offset<=size;print('RESUME_BYTES',offset,'TOTAL',size,flush=True)
        with local.open('rb') as src,sftp.open(remote,'r+b' if offset else 'wb') as dst:
            src.seek(offset);dst.seek(offset);dst.set_pipelined(True);last=time.time()
            while block:=src.read(512*1024):
                dst.write(block);offset+=len(block)
                if time.time()-last>15:print('SENT_BYTES',offset,flush=True);last=time.time()
        assert sftp.stat(remote).st_size==size;print('TRANSFER_COMPLETE',size,flush=True);sftp.close();client.close();break
    except Exception as exc:
        print('TRANSFER_RETRY',attempt+1,type(exc).__name__,flush=True);client.close()
        if attempt==5:raise
        time.sleep(3)
del secret
