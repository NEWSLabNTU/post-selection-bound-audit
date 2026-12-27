set -eu -o pipefail
test "$(id -un)" = thsxw
/usr/bin/python3 -IB - <<'PY'
import os,sys,time,subprocess,json,hashlib,stat,ctypes,errno
from pathlib import Path as P
home=P('/home/thsxw')
base=home/'MT139-CL1311-07-a01'
assert base.resolve()==base and base.stat().st_uid==os.getuid()
assert hashlib.sha256((base/'START.json').read_bytes()).hexdigest()=='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf'
def cmd(*args):return subprocess.check_output(args,text=True,timeout=6).strip()
def pidfile(k):
    f=base/k
    if f.exists() and f.resolve()==f:
        v=json.loads(f.read_bytes())
        assert type(v)==int and v>1
        return v
def sample():
    print('TIME_NS',time.time_ns(),'CLK',os.sysconf('SC_CLK_TCK'))
    print('GPU0',cmd('nvidia-smi','-i','0','--query-gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu','--format=csv,noheader,nounits'))
    gpu=cmd('nvidia-smi','-i','0','--query-compute-apps=pid,used_gpu_memory','--format=csv,noheader,nounits').splitlines()
    parent=pidfile('PARENT')
    assert parent==2496744
    for k in ('PARENT','formal_produce','formal_original_readback','certificate_produce','certificate_original_readback'):
        if k!='PARENT' and (base/(k+'.exit')).exists():continue
        pid=pidfile(k if k=='PARENT' else k+'.pid')
        if pid is None:continue
        p=P('/proc')/str(pid)
        try:
            assert p.stat().st_uid==os.getuid()
            s=(p/'stat').read_text().rsplit(')',1)[1].split()
            assert k=='PARENT' or int(s[1])==parent
            io=dict(line.split(': ') for line in (p/'io').read_text().splitlines())
            print('PROC',k,pid,s[0],s[1],s[19],s[11],s[12],s[39],(p/'wchan').read_text().strip(),io['read_bytes'],io['write_bytes'],'GPU_MiB',[v.split(',')[1].strip() for v in gpu if v.split(',')[0].strip()==str(pid)])
        except (ProcessLookupError,FileNotFoundError):print('TRANSITION_OR_ABSENT',k,pid)
    print('GPU_COMPUTE_PID_COUNT',len(gpu))
    print('SYSTEM',P('/proc/stat').read_text().splitlines()[0])
    for dev in ('nvme0n1p2','sda1'):
        print('DISK',dev,(P('/sys/class/block')/dev/'stat').read_text().strip())
    print('END_NS',time.time_ns(),flush=True)
# Administrative counts only. No shard, diagnostic content or window identifiers.
assert not any((base/n).exists() for n in ('HOLD','COMMON_STOP','EXIT'))
f=base/'formal.json'
assert f.is_file() and f.resolve()==f
record=json.loads(f.read_bytes())
assert record['counts']==[5858,3150786] and [x['rc'] for x in record['stages']]==[0,0]
assert set(record['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'}
print('F_RECEIPT_SHA',hashlib.sha256(f.read_bytes()).hexdigest())
for x in record['stages']:print('F_STAGE',x['stage'],x['pid'],x['begin'],x['end'],x['rc'])
c=base/'cold/certificate/LEDGER.jsonl'
def counts():
    if not c.exists():
        print('C_JOURNAL_NOT_PRESENT',time.time_ns())
        return
    assert c.resolve()==c and c.is_file()
    with c.open('rb') as journal:
        before=os.fstat(journal.fileno())
        assert before.st_size<16777216
        rows=[json.loads(line)['n_actions'] for line in journal.readlines(before.st_size) if line.endswith(b'\n')]
        after=os.fstat(journal.fileno())
    assert len(rows)<=5858 and all(type(v)==int and v>=0 for v in rows)
    ns=time.time_ns()
    print('C_COUNT',ns,len(rows),sum(rows),'JOURNAL_MTIME_NS',after.st_mtime_ns,'STABLE',before.st_size==after.st_size)
    if not rows:return
    # Diagnostic close before each ledger append is a timing proxy, not a journal timestamp.
    def mark(i):
        p=base/'audit/diagnostics'/('%04d.json'%i)
        assert p.resolve()==p and p.is_file()
        return p.stat().st_mtime_ns
    i=max(0,len(rows)-33)
    first=mark(0)
    marks=[mark(k) for k in range(i,len(rows))]
    assert first<=marks[0] and all(a<=b for a,b in zip(marks,marks[1:]))
    print('C_FIRST_DIAG_NS',first,'FIRST_ACTIONS',rows[0],'AFTER_FIRST_ACTIONS',sum(rows[1:]))
    print('C_RECENT_ZERO_BASE',i,'ACTIONS',rows[i:],'DIAG_NS',marks)
    print('C_RECENT_INTERVALS',len(marks)-1,'ACTIONS_AFTER_BASE',sum(rows[i+1:]),'ELAPSED_NS',marks[-1]-marks[0])
    pid=pidfile('certificate_produce.pid')
    if pid and not (base/'certificate_produce.exit').exists():
        p=P('/proc')/str(pid)
        try:
            assert p.stat().st_uid==os.getuid()
            statline=(p/'stat').read_text().rsplit(')',1)[1].split()
            assert int(statline[1])==2496744
            print('C_PID_ELAPSED_S',float(P('/proc/uptime').read_text().split()[0])-int(statline[19])/os.sysconf('SC_CLK_TCK'))
        except (ProcessLookupError,FileNotFoundError):print('C_TRANSITION_OR_ABSENT')
counts()
sample()
time.sleep(3)
sample()
counts()
print('END_FLAGS',[k for k in ('HOLD','COMMON_STOP','EXIT','certificate.json') if (base/k).exists()])
PY
