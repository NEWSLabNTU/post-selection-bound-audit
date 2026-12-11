"""Persistent restart decisions; ambiguous evidence is a stop, never a replay."""
from pathlib import Path
import hashlib,json,os,time,uuid,re
class StopResume(RuntimeError):pass
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write_new(p,value):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:json.dump(value,f,sort_keys=True,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
class Journal:
    def __init__(self,root):
        self.root=Path(root);self.root.mkdir(parents=True,exist_ok=True);self.events=[];self.broken=[]
        paths=sorted(self.root.glob('*.json'));numbered=[];observed=[];invalid=[]
        for p in paths:
            match=re.fullmatch(r'([0-9]{6})_([A-Za-z0-9_]+)\.json',p.name)
            if not match:invalid.append(p)
            else:numbered.append((int(match[1]),p));observed.append(int(match[1]))
        def stop(category,involved):
            files=[dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in involved]
            write_new(self.root.parent/('incomplete_records_'+uuid.uuid4().hex+'.json'),dict(category=category,files=files,observed_sequences=observed,decision='stop; originals preserved'))
            raise StopResume(category)
        if invalid:stop('invalid_filename',invalid)
        numbered.sort(key=lambda row:row[0])
        if [n for n,p in numbered]!=list(range(1,len(numbered)+1)):stop('sequence_gap_or_duplicate',paths)
        for number,p in numbered:
            try:
                row=json.loads(p.read_bytes())
                if set(row)!={'event','data','at','previous'}:raise ValueError('incomplete stage record')
            except (ValueError,UnicodeError):stop('incomplete_json',[p])
            expected=self.events[-1][1] if self.events else None
            if row['previous']!=expected:stop('chain_conflict',[p])
            self.events.append((row,sha(p)))
    def get(self,event):
        rows=[r['data'] for r,h in self.events if r['event']==event]
        if len(rows)>1:raise StopResume('duplicate immutable phase: '+event)
        return rows[0] if rows else None
    def put(self,event,data):
        if self.get(event) is not None:raise StopResume('phase already recorded: '+event)
        row=dict(event=event,data=data,at=time.time(),previous=self.events[-1][1] if self.events else None)
        p=self.root/('%06d_%s.json'%(len(self.events)+1,event));write_new(p,row);self.events.append((row,sha(p)));return data
    def has(self,event):return self.get(event) is not None
def next_action(remote,local):
    """Inputs are validated disk stages and authenticated remote snapshots."""
    gen=remote.get('generation',0);terminal=remote.get('terminal');prep=remote.get('prepare','absent');comp=remote.get('compare','absent')
    if gen not in (0,1,2):raise StopResume('unexpected generation')
    if gen>=2 and not local.get('raw_before'):raise StopResume('generation 2 exists without pre-continuation raw identity')
    if local.get('validated') and (gen!=2 or terminal!='completed'):raise StopResume('stage/remote conflict: validated but not generation 2 completed')
    if local.get('negative2') and not local.get('negative1'):raise StopResume('negative phase order conflict')
    if comp!='absent' and not local.get('negative2'):raise StopResume('comparison started before negative results')
    if gen and (not remote.get('uploaded') or prep!='completed'):raise StopResume('launch/preparation conflict')
    if not remote.get('uploaded'):
        if local.get('upload_intent'):raise StopResume('upload outcome unresolved; no replay')
        return 'upload'
    if prep=='failed':raise StopResume('preparation failed; no restart')
    if prep=='absent':
        if local.get('prepare_intent'):raise StopResume('preparation launch outcome unresolved; no replay')
        return 'prepare_launch'
    if prep=='running':return 'prepare_poll'
    if prep!='completed':raise StopResume('unknown preparation state')
    if not local.get('local_ready'):return 'prepare_fetch_local_case'
    if gen==0:
        if local.get('first_intent'):return 'attach_first_pending'
        return 'first_launch'
    if gen==1:
        if local.get('continue_intent'):return 'attach_continue_pending'
        if terminal is None:return 'attach_hold_c1'
        if terminal!='ack_timeout':raise StopResume('generation 1 did not end at C1 ack_timeout')
        if not local.get('raw_before'):return 'capture_before'
        return 'continue_once'
    if terminal is None:return 'attach_second'
    if terminal!='completed':raise StopResume('generation 2 terminal is not completed')
    if not local.get('validated'):return 'validate_completed'
    for phase in ('negative1','negative2'):
        if not local.get(phase):
            if local.get(phase+'_intent'):raise StopResume('negative action interrupted without result; no repeat: '+phase)
            return phase
    if comp=='failed':raise StopResume('comparison process absent/failed without completion; no restart')
    if comp=='running':return 'compare_poll'
    if comp=='completed':return 'compare_fetch_finalize'
    if comp=='absent':
        if local.get('compare_intent'):raise StopResume('comparison launch outcome unresolved; no replay')
        return 'compare_launch'
    raise StopResume('unknown comparison state')

def execute_step(remote,local,backend):
    """The driver and substitution tests call the same dispatcher."""
    action=next_action(remote,local)
    backend.perform(action)
    return action
