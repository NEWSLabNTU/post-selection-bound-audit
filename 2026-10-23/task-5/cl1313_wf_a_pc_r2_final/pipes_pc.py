"""Dedicated binary SSH legs. Only authenticated public metadata may go to stderr.
The Windows kernel connects stdout to peer stdin. Never record the byte stream."""
import os,sys,hashlib,json,time,subprocess,base64
from pathlib import Path
HOME=Path(__file__).resolve().parent
T=HOME.parent
SSH=Path(r'C:\Windows\System32\OpenSSH\ssh.exe')
EXE='66d3f42e4e82343157effb8c5116c1591f6fb3fa73aa3b2aa1090703fbb9e7b5'
ROLES=('export','receive')
PEERS=('arm-a100','newslab-server-241')
IPS=('10.2.15.142','10.4.42.241')
PINS=('SHA256:3J1VDNYB3TwJg0v5FvQhzBtOtig/77ZcaWfZmYVAHZI','SHA256:VbNtGgPHejm9HI23Eso75wYpexqQh5m6hvj1izW1cW8')
def need(x):
    if not x:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def cmd(r,remote):
    i=ROLES.index(r)
    ip=IPS[i]
    known=T/'cl471_wayformer_training/remote/known_hosts_142' if i==0 else Path.home()/'.ssh'/'known_hosts'
    need(sha(SSH.read_bytes())==EXE)
    rows=subprocess.run([str(SSH.with_name('ssh-keygen.exe')),'-F',ip,'-f',str(known)],capture_output=True,check=True).stdout.splitlines()
    keys=[x.split()[2] for x in rows if not x.startswith(b'#') and x.split()[1]==b'ssh-ed25519']
    need(len(keys)==1 and 'SHA256:'+base64.b64encode(hashlib.sha256(base64.b64decode(keys[0])).digest()).decode().rstrip('=')==PINS[i])
    return [str(SSH),'-T','-e','none','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
            '-o','UserKnownHostsFile='+str(known),'-o','HostKeyAlgorithms=ssh-ed25519','-o','UpdateHostKeys=no',
            '-o','PasswordAuthentication=no','-o','ConnectionAttempts=1','-o','ConnectTimeout=15',
            '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','-o','ForwardAgent=no',
            '-o','ClearAllForwardings=yes','-o','ControlMaster=no','-o','ControlPath=none','thsxw@'+ip,remote]
def remote(r,program):
    host=PEERS[ROLES.index(r)]
    return ('set -eu; umask 077; ulimit -c 0; test "$(id -un)" = thsxw; test "$(hostname)" = '+host+
            '; exec /usr/bin/env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES= /usr/bin/python3 -ISB '+program+
            ' 3<&0 4>&1 </dev/null >/dev/null')
class Pipes:
    def __init__(self,commands,persist,sample=False):
        self.jobs={}
        self.persist=persist
        self.sample=sample
        self.readers={}
        self.writers={}
        for r in ROLES:
            self.readers[r],self.writers[r]=os.pipe()
        self.commands={r:cmd(r,commands[r]) for r in ROLES}
        persist('binary_commands',dict(argv=self.commands,at=time.time_ns(),hostkeys=PINS,ssh=EXE,sample=sample))
    def start(self,r):
        need(r not in self.jobs and list(self.jobs)==list(ROLES[::-1])[:len(self.jobs)])
        other=ROLES[1-ROLES.index(r)]
        job=subprocess.Popen(self.commands[r],stdin=self.readers[r],stdout=self.writers[other],
                             stderr=subprocess.PIPE,close_fds=True,bufsize=0)
        self.jobs[r]=job
        os.close(self.readers.pop(r))
        if not self.sample:os.close(self.writers.pop(other))
        self.persist(r+'_ssh_start',dict(pid=job.pid,at=time.time_ns(),argv=sha(wire(self.commands[r]))))
    def close_handles(self):
        for fdmap in (self.readers,self.writers):
            while fdmap:os.close(fdmap.popitem()[1])
    def waits(self):
        self.close_handles()
        status={}
        for r,p in self.jobs.items():
            rc=p.wait(timeout=570)
            err=p.stderr.read(32768)
            status[r]=dict(pid=p.pid,at=time.time_ns(),rc=rc,stderr=sha(err))
            self.persist(r+'_ssh_exit',status[r])
        need(set(status)==set(ROLES) and all(x['rc']==0 and x['stderr']==sha(b'') for x in status.values()))
        return status
