"""Offline S13 Linux decision exercise. All process observations and signals use inert objects."""
import json
import os
import signal
from enum import IntEnum
from pathlib import Path
from unittest.mock import patch
import closeout_logic as original
import linux_lifetime as life
import target_preflight as preflight

class Child:
    def __init__(self,live):
        self.pid=77
        self.live=live
        self.exitcode=None if live else 0
        self.waits=[]
    def join(self,seconds):self.waits.append(seconds)
    def is_alive(self):return self.live

class Connection:
    def recv_bytes(self):raise EOFError()
    def close(self):pass

def drive(mode, observed=None):
    child=Child(mode in ('stall','uncertain'))
    owner=life.OwnedProcess(child)
    identity=dict(pid=child.pid,ppid=os.getpid(),uid=1234,start_ticks=908,boot_id='fixture')
    owner.identity=identity
    owner.fd=99
    signals=[]
    def send(fd,sig):
        assert fd==99
        signals.append(int(sig))
        if sig==signal.SIGKILL:
            child.live=False
            child.exitcode=-int(sig)
    def write(name,value):
        if mode=='secondary' and name=='ownership.json':raise OSError('inert write refusal')
    first={'stage':'primary','type':'Fixture','message':'first error'} if mode=='secondary' else None
    with patch.object(life,'exited',return_value=False),patch.object(life,'snapshot',return_value=identity if observed is None else observed),patch.object(life,'fd_pid',return_value=77),patch.object(life,'send_pidfd',side_effect=send),patch.object(life.os,'getuid',create=True,return_value=1234):
        result=original.close_owned(owner,Connection(),write,{},primary=first)
    return result,signals,child.waits

class LinuxSignal(IntEnum):
    SIGKILL=9
    SIGTERM=15

def run():
    with patch.object(signal,'SIGKILL',9,create=True),patch.object(signal,'Signals',LinuxSignal):
        return exercise()

def exercise():
    rows=[]
    def match(label,actual,expected):
        rows.append({'test':label,'expected':expected,'actual':actual,'passed':actual==expected})
        if actual!=expected:raise AssertionError(rows[-1])
    saved=json.loads(Path(__file__).with_name('PRECHECK_INPUTS.json').read_bytes())['prior_processes']['generations']['F4a.g1']
    with patch.object(os,'getuid',create=True,return_value=saved['uid']):
        match('saved identity absent',preflight.check_generation(saved,lambda pid:None),'named same-user PID absent')
        observed=dict(boot_id=saved['boot_id'],start_ticks=int(saved['start_ticks']))
        try:preflight.check_generation(saved,lambda pid:observed)
        except ValueError as exc:reason=str(exc)
        else:reason='accepted'
        match('same birth across string and integer representations',reason,'original identity still present or ownership uncertain')
        malformed=dict(saved,start_ticks='1e3')
        try:preflight.check_generation(malformed,lambda pid:None)
        except ValueError as exc:reason=str(exc)
        else:reason='accepted'
        match('malformed historical birth rejected',reason,'invalid historical start ticks')
    result,signals,waits=drive('normal')
    match('native positive decision',original.require_outcome('positive',result,True,'positive'),True)
    match('normal sends and waits',[signals,waits],[[],[10]])
    result,signals,waits=drive('stall')
    match('stalled outcome',original.require_outcome('stalled_child',result,False,'stalled_child'),True)
    match('only bound child receives bounded term and kill',[signals,waits],[[int(signal.SIGTERM),int(signal.SIGKILL)],[10,5,5]])
    match('parent linkage',life.parent_decision(42,42,42,signal.SIGKILL)['expected_ppid'],42)
    for name,before,after,sig in [('dead before arming',1,1,signal.SIGKILL),('died while arming',42,1,signal.SIGKILL),('not armed',42,42,0)]:
        try:life.parent_decision(42,before,after,sig)
        except life.LifetimeUnknown:refused=True
        else:refused=False
        match(name,refused,True)
    for name,changes in [('unrelated owner',{'ppid':2}),('reused birth',{'start_ticks':909}),('unresolved identity',{'uid':None})]:
        observed=dict(pid=77,ppid=os.getpid(),uid=1234,start_ticks=908,boot_id='fixture')
        observed.update(changes)
        result,signals,waits=drive('uncertain',observed)
        match(name,[result['ok'],signals,[x['stage'] for x in result['errors']]],[False,[],['terminate','kill','ownership']])
    result,signals,waits=drive('secondary')
    match('first error retained when evidence writer also fails',[result['ok'],[x['stage'] for x in result['errors']]],[False,['primary','write:ownership.json']])
    return {'passed':True,'method':'inert process, active S12 closeout and S13 decision functions','rows':rows}
if __name__=='__main__':
    print('S13_LIFETIME '+json.dumps(run(),sort_keys=True))

