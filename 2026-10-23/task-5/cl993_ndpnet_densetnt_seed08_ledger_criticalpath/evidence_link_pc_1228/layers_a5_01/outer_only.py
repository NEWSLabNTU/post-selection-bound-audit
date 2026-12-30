from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
# Dedicated A5 acceptance. Only frozen definitions, no old top-level loops.
checks={
  "ack28.py": "d6f934176c943c73ec7fe71483088f54bae3cf6905e655ed8c163916d26a97f0",
  "render28.py": "b3f1e515c9d9a5e383a147716abc0890b90604df9b0d8949b9d4379659d1e7f4",
  "receipt28.py": "000ae3effb1fc6da2e4e8be04089b04cd176eae8fc2d8feabcddc9b9c7df2b04",
  "once28.py": "e06829645ea370b09c607445b4fd3db6a40d15b9b6edaaa14d8ac8705a2b099e",
  "port28.py": "4f29acbe4671ce3f2d2396447a43ca50af298c189be8a1692bbb659da47414b8",
  "test_ack28_r2.py": "59a70ae06ecac5532ae6f46284edcaf75c31e3ac12c3d4fbd85d18af0a110bad",
  "test_ack28_r2.plan": "dd34a73b6e4d02f3a08727ba105543bca7a64e5b374069b7293eaba2cefbda97",
  "records/test_ack28_r2.pre": "e0236b4aa426318970708b021701264499a5485a3db849c2c8043deb97d0d908",
  "records/test_ack28_r2.post": "5c96a6cdff7ddb5589e5aa30beea89661c450fc4880a3d33066ea9c4161ae31e"
}
source={name:pinned(prev/name,v) for name,v in checks.items()}
diag=pinned(work/'records/observe_layer.post','7b075e0a357a8e7f3756a3690a91d4b781dfaf52b4b44cd7d0ac03762da224c4').decode().splitlines()
ck('observed fixture read order',[int(s.split()[-1]) for s in diag if s.startswith('call read ')],[4,5,6])
ck('previous diagnostic phase','virtual call entered True returned bytes assigned False metadata created False wrapper return created False' in diag,True)
pre=source['records/test_ack28_r2.pre'].decode('utf8').splitlines()
ck('old pair',pre,[checks['test_ack28_r2.py'],checks['test_ack28_r2.plan']])
old=source['records/test_ack28_r2.post'].decode('utf8').splitlines()
ck('old entire run did not pass',old[0],'script_plan_same=True rc=1')
ck('saved exception',old[-1],'AssertionError: unexpected')
station='ok missing seed outer-seed step stage time plan hash extra body-seed under over payload footer manifest index intake rehash duplicate size link mode owner hardlink changed short'.split()
before='no-handoff spent'.split()
cases='timeout false-ok other-request other-log other-stdout wrapper-error stderr'.split()
good='HISTORICAL_ACK_MATCH'
prior=[s for s in old if ' expected=observed ' in s]
ck('prior order with no extra successes',[s.split()[0] for s in prior],station+before)
for name,line in zip(station+before,prior):
    expect='REFUSED' if name in before else ('0 '+(good+' ')*2+good if name=='ok' else
        '70 '+good+' '+('MISSING' if name=='missing' else 'NOT_VERIFIED')+' NOT_CHECKED')
    ck('prior output '+name,line,name+' expected=observed '+expect)
print('REUSED ONLY',len(station),'station results,',len(before),'pre-call results. Original failure retained.')
# Read the original, byte-pinned local virtual fixture definitions only.
program=ast.parse(source['test_ack28_r2.py'])
loops=[n for n in program.body if isinstance(n,ast.For)]
ck('excluded root loops',[n.lineno for n in loops],[163,172])
ck('station cases',ast.literal_eval(loops[0].iter.func.value).split(),station)
ck('outer cases',ast.literal_eval(loops[1].iter.func.value).split(),before+cases)
program.body=[n for n in program.body if n.lineno<163]
scope={'__file__':str(prev/'test_ack28_r2.py')}
exec(compile(program,'<fixture definitions>','exec'),scope)
D,C=scope['D'],scope['C']
raw_synthetic=scope['synthetic']
fake=scope['Fake']
key='20261006 20261007 20261008'.split()
clean=json.dumps(dict.fromkeys(key,good),sort_keys=True).encode('ascii')+b'\n'
invalid='NO_ACCEPTANCE'
# No fabricated successful handoff or real file provider. Port is the original all-virtual fixture.
class Observer(fake):
    def __init__(self,case):
        super().__init__(case)
        devices.append(self)
def only_normal_input(outer):
    events.append('inner')
    ck('isolated caller',outer,case)
    rc,body=raw_synthetic('ok')
    ck('one device',len(devices),1)
    ck('inner reads',devices[0].reads,[4,5,6])
    ck('no open descriptors',len(devices[0].refs),0)
    ck('inner exit',rc,0)
    ck('inner status',body,clean)
    events.append('ok')
    return rc,body
scope['Fake']=Observer
scope['synthetic']=only_normal_input
class Outer(scope['Port']):
    def original(self,argv):
        events.append('call')
        result=super().original(argv)
        events.append('packaged')
        return result
    def retain(self,p):
        super().retain(p)
        events.append('retained')
    def only_this_receipt(self,n,hw):
        events.append('receipt')
        return super().only_this_receipt(n,hw)
    def retain_status(self,z):
        events.append('accepted')
        super().retain_status(z)
for case in cases:
    print('CASE',case,flush=True)
    events,devices=[],[]
    port=Outer(case)
    refused=None
    try:
        D.after_release(port,C)
    except ValueError as ex:
        refused=str(ex)
    ck('original refused',refused,'STOP' if case=='wrapper-error' else invalid)
    ck('one invocation and one virtual claim',(port.called,port.claims,port.locked),(True,1,True))
    ck('ordered return, no repeat',events,['call','inner','ok','packaged','retained']+([] if case=='wrapper-error' else ['receipt']))
    ck('no acceptance',hasattr(port,'last'),False)
    ck('unchanged inner output',port.data,clean)
    ck('outer transcript',port.p.stdout,clean+b'\n[ssh_log] #4 host=fake.241 rc=0\n')
    expected={'host':'fake.241','n':4,'start':'2026-01-01T00:00:01+08:00','end':'2026-01-01T00:00:02+08:00',
              'rc':0,'request_sha256':sha(scope['q']),'stdout_sha256':sha(clean),'stderr_sha256':sha(b'')}
    edits={'timeout':{'rc':'timeout'},'false-ok':{'rc':70},'other-request':{'request_sha256':sha(b'other')},
           'other-log':{'n':5},'other-stdout':{'stdout_sha256':sha(b'other')}}
    expected.update(edits.get(case,{}))
    ck('only specified fixture metadata mutation',port.meta==json.dumps(expected,sort_keys=True).encode(),True)
    ck('wrapper return',port.p.returncode,int(case=='wrapper-error'))
    ck('wrapper stderr',port.p.stderr,b'p' if case=='stderr' else b'')
    print('REJECTED',case,'station=0 reads=4,5,6 wrapper_calls=1 accepted=0')
print('COVERAGE',len(station),len(before),len(cases),'synthetic only. Nothing submitted.')
