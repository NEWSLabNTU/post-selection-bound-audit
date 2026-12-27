"""PC RAM only. Attach to the two authorized binary Popen handles. No launcher or keys.
The original operator provides independently authenticated full argv digests,
unspent one-scope admission and deadlines. Private channels must own stdout exclusively."""
import hashlib, json, threading, time
from pathlib import Path
from . import relay

LIMITS=(8000656,919)
RELAY='7340cb1eafc93c8d1da6936d652f4fb0a8a26cdab7a77cfb693febd885bee86d'
SSH='66d3f42e4e82343157effb8c5116c1591f6fb3fa73aa3b2aa1090703fbb9e7b5'
EXE=Path(r'C:\Windows\System32\OpenSSH\ssh.exe')
def sha(b):return hashlib.sha256(b).hexdigest()
def need(q):
    if not q:raise ValueError('C hold')

class MemoryOnly:
    def __init__(self,jobs,argv_sha,expiry,outer_expiry):
        need(sha(Path(relay.__file__).read_bytes())==RELAY and sha(EXE.read_bytes())==SSH)
        need(len(jobs)==len(argv_sha)==2 and jobs[0] is not jobs[1])
        need(time.time()<expiry<=outer_expiry and expiry-time.time()<=86400)
        for p,h,ip in zip(jobs,argv_sha,('10.2.15.118','10.4.42.241')):
            need(Path(p.args[0])==EXE and p.args[-2]=='thsxw@'+ip)
            need(sha(relay.canon(p.args))==h and p.poll() is None)
            need(p.stdin is not None and p.stdout is not None and p.stderr is not None)
            need(all(x in p.args for x in ('-T','BatchMode=yes','StrictHostKeyChecking=yes',
                                          'ForwardAgent=no','ClearAllForwardings=yes')))
        self.jobs=tuple(jobs)
        self.until=expiry
        self.outer=outer_expiry
        self.used=False
        self.finished=False
    def exchange(self):
        # Three independently sealed directions per scope, in the original seed order.
        try:
            pipes=[relay.Stream(j.stdout,j.stdin,self.until) for j in self.jobs]
            for _ in range(3):
                relay.relay(*pipes,LIMITS,self.until)
            for j in self.jobs:j.stdin.close()
            need(time.time()<self.until)
            self.finished=True
        except BaseException:
            self.finished=False
    def once(self):
        need(not self.used and time.time()<self.until)
        self.used=True
        t=threading.Thread(target=self.exchange,daemon=True)
        t.start()
        t.join(max(0,self.until-time.time()))
        need(not t.is_alive() and self.finished and time.time()<self.until)
        # No routine output is allowed on the binary or diagnostic legs.
        # Wait for the authentic original returns, never terminate or relaunch them.
        codes=tuple(p.wait(timeout=max(0,self.outer-time.time())) for p in self.jobs)
        need(codes==(0,0) and time.time()<self.outer)
        for p in self.jobs:need(p.stdout.read(1)==b'' and p.stderr.read(1)==b'')
        return dict(direct=False,outer=codes,eof=True)
