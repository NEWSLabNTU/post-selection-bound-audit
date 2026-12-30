"""Increment only. Synthetic JSON, in-memory counter, and non-executing program wiring."""
import re,ast,json,hashlib,sys,types,zipfile,io,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
def need(v):
    if not v:raise ValueError('increment')
def fail(f):
    try:f()
    except (ValueError,KeyError):return
    raise ValueError('missed negative')
def sha(b):return hashlib.sha256(b).hexdigest()
def data(f,h):
    b=(D/f).read_bytes()
    need(sha(b)==h)
    return b
bundle=data('batch_k.pyz','adc7648601e8397ac477683d4d6d7d02db82b69bfdb84462b528982dec00001c')
shell=data('site_k.sh','833baa555dc63db1895e510097ffc389d86cdbe63ea32f0358472ca51046ed9f')
boot={}
exec(compile(data('boot_k.py','89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400'),'boot_k.py','exec'),boot)
api=boot['load'](bundle,sha(bundle))
fail(lambda:api.sources(leader='06',deadline=1,batch_pin=sha(b'fiction'),unavailable_pin=sha(b'fiction2'),
                         verified_disposition='PENDING'))
with zipfile.ZipFile(io.BytesIO(bundle)) as z:
    mod=types.ModuleType('limits_k')
    exec(compile(z.read('limits_k.py'),'limits_k.py','exec'),vars(mod))
    parent=ast.parse(z.read('parent_k.py'))
    reader=ast.parse(z.read('fixed_k.py'))
    with zipfile.ZipFile(io.BytesIO(z.read('cold/w06.pyz'))) as child:
        need('fixed_k.py' not in child.namelist() and 'anchor_k.py' not in child.namelist())
        need(z.read('limits_k.py')==child.read('limits_k.py'))
    need(sha(z.read('cold/w06.pyz'))==api.wf.PROGRAM)
def calls(tree,func):
    return [t.lineno for t in ast.walk(tree) if isinstance(t,ast.Call) and ast.unparse(t.func)==func]
need(len(calls(reader,'os.open'))==len(calls(reader,'f.read'))==1)
need(len(calls(parent,'buf.start'))==len(calls(parent,'buf.claim'))==len(calls(parent,'os.mkdir'))==1)
need(calls(parent,'os.mkdir')[0]<calls(parent,'buf.start')[0]<calls(parent,'start')[0])
print('PASS single claimed reader in parent, no fixed reader in worker, undecided source stops')
def dump(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def make(i):
    s='f'+str(i)
    return s,dict(scenario_id=s,sdc_id=i,path='/fictitious/a/'+s+'.pkl',sha256=sha(s.encode()),
                  extra={'unrelated':['NO_DECODE',{'odd':'},"'}]})
all_rows=dict(make(i) for i in reversed(range(5867)))
raw=dump({'annotations':{'trap':'NO_DECODE'},'locators':all_rows,'tail':'NO_DECODE'})
observed=[]
def limited(s):
    need(type(s) is bytes and b'NO_DECODE' not in s and len(s)<=70)
    observed.append(len(s))
    return json.loads(s)
mod.json=types.SimpleNamespace(loads=limited,dumps=json.dumps)
fail(lambda:mod.packet(raw,sha(raw+b'!'),'/fictitious'))
need(not observed)
count=[]
def one():
    count.append(1)
    return mod.packet(raw,sha(raw),'/fictitious')
batch=mod.Batch()
batch.start(one)
need(len(observed)==5*5867 and len(count)==1)
fail(lambda:batch.start(one))
need(len(count)==1)
mod.json=json
a=batch.claim('06')
need(b'NO_DECODE' not in a and b'extra' not in a and b'annotations' not in a)
want=[(i,'f'+str(i),str(i),i%700==0) for i in range(5867)]
matched=mod.unpack(a,'/fictitious',want)
need(len(matched)==5858 and matched[0]==('/fictitious/a/f1.pkl',sha(b'f1')))
bad=want[:];bad[1]=(1,'f1','different',False)
fail(lambda:mod.unpack(a,'/fictitious',bad))
fail(lambda:mod.unpack(a[:-1]+b'!', '/fictitious',want))
print('PASS pre-decode digest, four projected fields only, opaque extras and annotations, original order, SDC and damaged pipe rejection')
fail(lambda:batch.claim('06'))
need(a is batch.claim('08') and a is batch.claim('07'))
fail(lambda:batch.claim('pool'))
batch.close()
fail(lambda:batch.start(one))
need(len(count)==1 and batch.buffer is None)
b=mod.Batch()
def exhausted():
    raise ValueError('first failed')
fail(lambda:b.start(exhausted))
fail(lambda:b.start(one))
fail(lambda:b.claim('07'))
need(len(count)==1)
print('PASS single buffer with three separate claims, duplicate, wrong batch, release and failure non-reopen')
wrapper=data(D.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
for name in ('DENY','RM'):
    item,=[v for v in ast.parse(wrapper).body if isinstance(v,ast.Assign) and isinstance(v.targets[0],ast.Name) and v.targets[0].id==name]
    need(not re.search(ast.literal_eval(item.value.args[0]),shell.decode()))
inner=shell.split(b"runner='",1)[1].split(b"'\ntmux new-session",1)[0]
need(shell.count(b'tmux new-session')==1 and inner.count(b' -IB -X utf8 ')==1)
for script in (shell,inner):
    result=subprocess.run([sys.argv[1],'--noprofile','--norc','-n'],input=script,capture_output=True)
    need(result.returncode==0 and not result.stdout and not result.stderr)
print('PASS one batch launcher, both syntax layers only, unchanged wrapper patterns')
