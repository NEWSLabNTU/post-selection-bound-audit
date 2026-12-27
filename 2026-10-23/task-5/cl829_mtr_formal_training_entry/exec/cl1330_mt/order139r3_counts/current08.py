import os,time,subprocess,json
from pathlib import Path
from closed08 import START,NEXT,need
from supervisor import read
def no(p):need(not os.path.lexists(p))
BOOT='b35a1891-b2cd-4c17-b713-602f9e4d28bc'
def active():
    need(boot()==BOOT)
    for n in ('HOLD','COMMON_STOP','EXIT','CLOSED.json','certificate_produce.exit',
              'certificate_produce.done','certificate_original_readback.task'):
        no(NEXT/n)
    need(json.loads(read(NEXT/'PARENT'))==4021607 and json.loads(read(NEXT/'certificate_produce.pid'))==3217429)
    need(json.loads(read(NEXT/'certificate_produce.task'))==dict(stage='certificate_produce',parent=4021607,start=START))
    read(NEXT/'formal.json','0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439')
    for pid,tick in ((4021607,1141562446),(3217429,1142361740)):
        p=Path('/proc')/str(pid)
        need(p.stat().st_uid==1000090)
        z=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(z[0] not in (b'Z',b'X') and int(z[19])==tick and (pid==4021607 or int(z[1])==4021607))

def resident():
    active()
    rows=subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-compute-apps=pid,used_gpu_memory',
        '--format=csv,noheader,nounits'],text=True,timeout=10).splitlines()
    v,=[int(line.split(',')[1]) for line in rows if line.split(',')[0].strip()=='3217429']
    active()
    need(0<v<=12288)
    return v

def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
