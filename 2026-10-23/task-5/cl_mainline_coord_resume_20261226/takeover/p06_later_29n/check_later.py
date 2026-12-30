"""PC only. Generated routes in RAM; disk adapter uses no operating system calls."""
from hashlib import sha256
from pathlib import Path
from types import ModuleType
import json

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
ROOT = T5/'cl1332_mtr_nuplan_118'
BASE = ROOT/'primary_29a'
J = BASE/'env_29h/29i/29j'
Y = ROOT/'exec/dev0607_gate26_pc01'
CODE = (J/'volume29j.py', J/'sources29j.py', Y/'prepare.py',
        HERE.parent/'budget29j/desk29j.py', BASE/'collect_29f/disks06.py',
        BASE/'admin_29d/receive06.py', Y/'prestart_admin_1228/admin_link.py')
REFS = {
    'DISPATCH_PRIMARY_29N.md':'c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37',
    'CLAIMS_DISPATCH_PRIMARY_29N.txt':'e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64',
    'P06_VOLUME_ORDER_29J.md':'ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb',
    'P06_P09_ORIGIN_29K.md':'1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d'
}
def eq(label, got, want):
    print(label,'observed',got,'expected',want, flush=True)
    if got != want:
        raise AssertionError(label)

def deny(label, f, exc, reason):
    try:
        f()
    except exc as err:
        eq('REJECT '+label, str(err), reason)
    else:
        eq(label, 'returned', reason)

def digest(b):
    return sha256(b).hexdigest()

for name,want in REFS.items():
    eq(name,digest((HERE.parent/name).read_bytes()),want)
receipt = (HERE.parent/'CLAIMS_DISPATCH_PRIMARY_29N.txt').read_text(encoding='utf8').splitlines()
eq('dispatch pin',receipt[1].split()[-1], REFS['DISPATCH_PRIMARY_29N.md'])
eq('receipt',receipt[-1],'RESULT: PASS')
raw = (HERE/'later.py').read_bytes()
eq('adapter',digest(raw),'6b2d304b49ea644e16f20030b98093d57a9265d1670db434ad019f7310215d9b')
L = ModuleType('later')
exec(compile(raw, 'later.py', 'exec'), L.__dict__)
files = {p.name:p.read_bytes() for p in CODE}
for k,v in L.PINS.items():
    eq(k,digest(files[k]),v)
src = L._code(files,'sources29j.py')
for name in files.keys()-L.PINS.keys():
    eq(name,digest(files[name]),src.PINS[name])
vol = L._code(files,'volume29j.py')
desk = src.module(files,'desk29j.py')
admin = src.module(files,'admin_link.py')
receiver = src.module(files,'receive06.py')
steps = ('02_s06_score','03_s07_f3','04_s07_score')
eq('later only',L.STEPS,steps)
deny('01 blocked', lambda: L.bind(files,'01_s06_f3',issue='a',lease='b',group='c'),
     L.Missing,'later_only')
deny('no actual route loaded',lambda:L.bind(files,steps[0],issue='a',lease='b',group='c'),
     KeyError, "'BINDINGS_0607.in.json'")

class SimulatedRoute:
    """Only the two routing envelope types are fabricated. Ordinary modules stay pinned."""
    module = staticmethod(src.module)
    def __init__(self, step, seed, purpose):
        self.step = step
        spec = dict(step=step,seed=seed,mode=step.split('_')[-1],split='dev',
                    control=desk.CONTROL_ROOT+step)
        self.stub = json.dumps(dict(spec_template=spec)).encode()
        sequence = [None]*4
        sequence[desk.STEPS.index(step)] = dict(step=step,seed=seed,mode=spec['mode'],
                      purpose=purpose,extension={'sha256':digest(self.stub)})
        self.index = json.dumps(dict(sequence=sequence)).encode()
    def checked(self, files, name):
        return {'BINDINGS_0607.in.json': self.index, self.step+'.in': self.stub}[name]

class Fake:
    def __init__(self, step):
        self.mark = []
        self.round = 0
        self.base = steps.index(step)*10000000000+1000000000
        self.mounts, self.map, self.sys = {}, {}, {}
        for i,(role,suffix,free) in enumerate((('home','sda',110067109284),('evo','sdb',115000000300))):
            number,whole = '8:'+str(i*16+1),'8:'+str(i*16)
            ata = '/sys/devices/pci/ata'+str(i+1)
            disk = ata+'/block/'+suffix
            leaf = disk+'/'+suffix+'1'
            self.mounts[desk.PARENTS[role]] = (101+i,501+i,number,free,1)
            self.map.update({'/sys/dev/block/'+number:leaf, '/sys/dev/block/'+whole:disk,
                             disk+'/device':ata+'/controller', disk+'/device/subsystem':'/sys/bus/scsi'})
            self.sys.update({leaf+'/dev':number,leaf+'/partition':'1',disk+'/dev':whole,
                             disk+'/device/type':'0',disk+'/device/wwid':'naa.'+str(i+1)*16,
                             leaf+'/stat':1+i*2})
    def now(self):
        return self.base+2000000000*self.round
    def pause(self, s):
        eq('pause',s,2)
        self.round += 1
    def directory(self,path,parent):
        if parent:
            return self.mounts[path]
        self.mark.append(path)
        return 101
    def resolve(self,path):
        return self.map[path]
    def text(self,path):
        v = self.sys[path]
        if type(v) is int:
            return '0 0 0 0 0 0 %s 0 0 0 0' % (100+v*self.round)
        return v

def ticket(n,dev,kind,total,reflected):
    return dict(obligation=n,dev=dev,kind=kind,total=total,reflected=reflected)

for plan in L.plans(files):
    step = plan['step']
    print('PLAN',plan)
    scoring = step.endswith('score')
    seed = 20261006 if step == steps[0] else 20261007
    purpose = 'scoring' if scoring else 'minimum_usability_gate'
    original = dict(primary=31788548096 if scoring else 268435456,
                    backup=21289803776 if scoring else 268435456,control=67108864)
    eq('planning',plan['planning_cost'],original)
    eq('minimum',plan['required_at_floor'],dict(primary=100000000000,backup=100000000000))
    floor = 'sim.'+step
    stage = L._Stage(SimulatedRoute(step,seed,purpose),vol,files,step,floor+'.i',floor+'.l',floor)
    sim = Fake(step)
    body = stage.sample(io=sim,interval_s=2)
    eq('target twice',sim.mark,['/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/'+step]*2)
    deny('reuse',lambda:stage.sample(io=sim,interval_s=2),L.Missing,'sampling_instance')
    scope = dict(step=step,seed=seed,purpose=purpose,issue=floor+'.i',lease=floor+'.l')
    packet = dict(kind='disks',origin='synth',scope=scope,recipient=receiver.RECEIVER,body=body)
    c = ticket('o1',101,'promise',500,100)
    keeper = dict(scope=scope,station_log=dict(dev=101),charges_complete=True,
                  charges=[c,dict(c), ticket('o2',101,'log',20,0),ticket('o3',102,'shared',500,200)])
    estimate = dict(scope=scope,origin='synth',cost=original,duration_ns=28800000000000)
    def probe(packet=packet,keeper=keeper,estimate=estimate,group=floor,now=sim.now()):
        refs = {k:dict(group=group,projection=admin.pin(obj),receipt=digest((floor+k).encode()))
                for k,obj in (('disks',packet),('keeper',keeper),('estimate',estimate))}
        proof = dict(group=group,refs=refs,scope=scope,disjoint=True,fresh_at_handoff=True,
                     window_ns=[sim.base,sim.now()+1])
        return stage.account(packet,keeper,estimate,proof,now)
    layout = probe()
    print('SYNTHESIS',layout)
    need = dict(primary=111788548096,backup=101289803776) if scoring else plan['required_at_floor']
    eq('asymmetric',layout['required'],need)
    eq('net',[layout['volumes'][k]['net'] for k in ('home','evo')],[110000000000,115000000000])
    eq('short',layout['volumes']['home']['short']['primary'],1788548096 if scoring else 0)
    eq('options',layout['primary_options'],dict(home=not scoring,evo=True))
    eq('choice',layout['candidate'],'evo' if scoring else 'home')
    eq('round_up',probe(estimate=dict(estimate,duration_ns=28800000000001))['billed_seconds'],28801)
    deny('wrong group',lambda:probe(group='sim.other'),L.Missing,'administrative_identity')
    deny('expired',lambda:probe(now=sim.now()+1),vol.Hold,'fresh_window')
    deny('unknown',lambda:probe(keeper=dict(keeper,charges_complete=False)),vol.Hold,'incomplete')
    deny('no log',lambda:probe(keeper=dict(keeper,charges=keeper['charges'][:2]+keeper['charges'][3:])),
         vol.Hold,'log_estimate')
    deny('old control',lambda:probe(packet=dict(packet,body=dict(body,control=desk.CONTROL_ROOT+'01_s06_f3'))),
         stage._service.receiver.Hold,'control')
    b = body['rounds'][1]['parents']['evo']
    b['f_bavail'] = need['backup']-1+300
    low = probe()
    eq('low',[low['disposition'],low['candidate'],low['volumes']['evo']['short']['backup']],
       ['HOLD:capacity',None,1])
    b['f_bavail'] += 1
    eq('exact backup',probe()['volumes']['evo']['short']['backup'],0)
    b['f_bavail'] = 115000000300
    b['write_sectors'] += 11000
    eq('excess',probe()['disposition'],'HOLD:rate.evo')
print('END SYNTHETIC 02 03 04')
