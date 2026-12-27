"""First-boundary checks only. No old programs, external inputs or services."""
from dataclasses import replace
from pathlib import Path
from types import ModuleType
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE / 'bind_first.py'
PIN = 'a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a'
N = 5858
MODEL = 'NDPNet'
SEED = 20261006
ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261006/'
NAMES = (ROOT+'seed.json', ROOT+'actions.jsonl')
stats = [0, 0]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, got, want):
    print(label, 'observed', repr(got), 'expected', repr(want), flush=True)
    if got != want:
        raise SystemExit(1)


source = SOURCE.read_bytes()
check('candidate before', sha(source), PIN)
mod = ModuleType('ndp_boundary_local')
sys.modules[mod.__name__] = mod
exec(compile(source, str(SOURCE), 'exec'), mod.__dict__)


def token(tag):
    return sha(('SYNTHETIC ONLY ' + tag).encode())


def dump(d):
    return json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False).encode('utf8')


# Only these synthetic callbacks stand in for externally verified original code.
# Their synthetic hashes and encodings do not describe a deployed writer.
def ids_digest(ids):
    return sha(b'ID-LIST\n'+b'\n'.join(x.encode('utf8') for x in ids))


def identity(items):
    return sha(dump(items))


def fold_of(key):
    return (int(key[1:]) * 3 + 2) % 5


def pair_digest(keys, folds):
    # Literal independent serialization for this fixture's key alphabet.
    chunks = [b'["\\u7a97' + k[1:].encode('ascii') + b'",' + str(f).encode('ascii') + b']'
              for k,f in zip(keys,folds)]
    return sha(b'[' + b','.join(chunks) + b']\n')


keys = tuple('窗%04d' % i for i in range(N))
folds = tuple(fold_of(k) for k in keys)
pairs = pair_digest(keys, folds)
order = ids_digest(keys)
writer_fold = identity(list(zip(keys,folds)))
check('three distinct encodings', len({pairs,order,writer_fold}), 3)
check('fixture source labels', mod.FIRST, NAMES)
lines = tuple(dump(dict(id=k,fold=f,index=i))+b'\n' for i,(k,f) in enumerate(zip(keys,folds)))
normal = b''.join(lines)
meta = dict(model=MODEL,scope='T1',seed=SEED,binding=token('configuration'),
            ordered_ids_sha256=order,fold_sha=writer_fold,rows=sha(normal))


def fixture(row_data=normal, change=None, explicit=False):
    # All metadata for a row fixture are made in memory, before any calls.
    obj = dict(meta,rows=sha(row_data))
    if change:
        obj.update(change)
    seed = dump(obj)
    old = sha(row_data) if explicit else None
    req = mod.Binding(MODEL,'T1',SEED,NAMES,token('administrative acceptance'),
                      token('configuration'),token('writer'),sha(seed),
                      token('prior order'),order,token('fold source'),old,
                      pairs if explicit else None)
    org = mod.Origin(replace(req),keys,ids_digest,fold_of,identity)
    inputs = {NAMES[0]:sha(seed)}
    if explicit:
        inputs[NAMES[1]] = old
    return dict(expected=req,origin=org,inputs=inputs,entry_pin=req.previous_pair_pin,
                seed=seed,rows=row_data)


def exercise(label, f, category, expected_calls, own_pair=None):
    calls = []
    supplied = []
    def read(path,pin):
        calls.append(path)
        supplied.append(pin)
        if path == NAMES[0]: return f['seed']
        if path == NAMES[1]: return f['rows']
        raise AssertionError('unexpected path')
    result = None
    try:
        result = mod.bind_first(expected=f['expected'],resolve_origin=lambda:f['origin'],
                                inputs=f['inputs'],entry_pin=f['entry_pin'],read_sealed=read)
        status = 'pass'
    except mod.Refuse as e:
        status = str(e)
    check(label+' result',status,category)
    check(label+' paths',tuple(calls),NAMES[:expected_calls])
    if result is not None:
        check(label+' passed pins',supplied,[sha(f['seed']),sha(f['rows'])])
        check(label+' same buffers',
              (result.buffers[0] is f['seed'],result.buffers[1] is f['rows']),(True,True))
        check(label+' independent keys and folds',(result.keys==keys,result.folds==folds),(True,True))
        check(label+' pair',result.order_folds_sha,pairs)
        stats[0] += 1
    else:
        stats[1] += 1
    if own_pair is not None:
        seen = [json.loads(row) for row in f['rows'].splitlines()]
        self_digest = sha(json.dumps([[r['id'],r['fold']] for r in seen],
                            separators=(',',':'),ensure_ascii=True).encode('ascii')+b'\n')
        check(label+' forged self-check',self_digest,own_pair)
        check(label+' different from original',own_pair != pairs,True)


exercise('P1 seed-only',fixture(),'pass',2)
exercise('P2 prior commitments',fixture(explicit=True),'pass',2)

# One change to one independent binding. Each refusal must precede the row call.
for field,value,why in (
        ('model','X','identity'),('scope','X','identity'),('seed',SEED+1,'identity'),
        ('names',NAMES[::-1],'paths'),('receipt_sha',token('wrong receipt'),'release'),
        ('config_pin',token('wrong configuration'),'release'),
        ('writer_sha',token('wrong writer'),'release'),
        ('seed_sha',token('wrong seed'),'release'),
        ('order_source_sha',token('wrong order source'),'release'),
        ('ids_sha',token('wrong ids'),'release'),
        ('fold_source_sha',token('wrong fold source'),'release'),
        ('receipt_sha',None,'receipt_sha'),('config_pin',None,'config_pin'),
        ('writer_sha',None,'writer_sha'),('order_source_sha',None,'order_source_sha'),
        ('previous_row_pin',token('extra row pin'),'release'),
        ('previous_pair_pin',token('extra pair pin'),'release')):
    f = fixture()
    f['origin'] = replace(f['origin'],binding=replace(f['origin'].binding,**{field:value}))
    exercise('P1 origin '+field+(' missing' if value is None else ''),f,why,0)

f = fixture()
f['origin'] = None
exercise('P1 no origin',f,'origin',0)
f = fixture()
f['origin'] = replace(f['origin'],binding=f['expected'])
exercise('P1 echo',f,'release',0)
f = fixture()
f['seed'] += b' '
exercise('P1 seed raw bytes',f,'seed-bytes',1)
for k,v,why in [('binding',token('wrong'),'seed-config'),('seed',SEED+1,'seed-id'),
                ('rows',None,'seed-rows'),('ordered_ids_sha256',writer_fold,'seed-order'),
                ('fold_sha',pairs,'seed-fold')]:
    exercise('P1 seed field '+k,fixture(change={k:v}),why,1)
f = fixture(explicit=True)
f['inputs'].pop(NAMES[1])
exercise('P1 drop row pin',f,'row-pin',0)
f = fixture(explicit=True,change={'rows':token('other rows')})
exercise('P1 unequal row pins',f,'seed-rows',1)
f = fixture()
f['rows'] += b' '
exercise('P1 row raw bytes',f,'row-bytes',2)

f = fixture()
f['origin'] = replace(f['origin'],keys=keys[::-1])
exercise('P2 changed source order',f,'original-order',0)
f = fixture()
f['origin'] = replace(f['origin'],fold_of=None)
exercise('P2 no original function',f,'codec',0)
for v,kind in [(None,'drop'),(order,'key digest'),(writer_fold,'writer digest')]:
    f = fixture(explicit=True)
    f['entry_pin'] = v
    exercise('P2 prior pair '+kind,f,'entry-pin',0)
# All payload wrappers for each malformed synthetic object are internally
# consistent. Only its identified data field differs. Never mutate the oracle.
def forged(k,v,why):
    head = json.loads(lines[0])
    head[k] = v
    rows = dump(head)+b'\n'+b''.join(lines[1:])
    own = pair_digest((head['id'],)+keys[1:],(head['fold'],)+folds[1:])
    exercise('P2 forged '+k,fixture(rows),why,2,own)
forged('id','窗9000','row-order')
forged('fold',(folds[0]+1)%5,'row-fold')
swap = lines[1]+lines[0]+b''.join(lines[2:])
swap_pair = pair_digest((keys[1],keys[0])+keys[2:],(folds[1],folds[0])+folds[2:])
exercise('P2 same set wrong order',fixture(swap),'row-order',2,swap_pair)
exercise('P2 omitted last row',fixture(b''.join(lines[:-1])),'row-count',2)
bad = dump(dict(id=keys[0],fold=float(folds[0]),index=0))+b'\n'+b''.join(lines[1:])
exercise('P2 non-integer fold',fixture(bad),'row-fold',2)
f = fixture(explicit=True)
f['entry_pin'] = swap_pair
f['origin'] = replace(f['origin'],binding=replace(f['origin'].binding,previous_pair_pin=swap_pair))
f['expected'] = replace(f['expected'],previous_pair_pin=swap_pair)
exercise('P2 even matching external pair contradicted by independent order',f,'approved-pairs',0)
check('candidate after',sha(SOURCE.read_bytes()),PIN)
print('Accepted and expected refusals',*stats)
print('SYNTHETIC ONLY. No real signer, old code execution or payload access.')
