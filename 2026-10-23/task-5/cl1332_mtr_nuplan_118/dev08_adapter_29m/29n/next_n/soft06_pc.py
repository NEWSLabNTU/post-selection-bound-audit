"""PC-only assembly, no sender. All detached references come from outside the observer.

The coordinator authenticates original administrative documents and their
normalization before supplying pins. No document is inferred from measurements.
"""
import hashlib
import json
from types import ModuleType

BIND='2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066'
EXT='56b56079e11748040c89c71db5cc1a1ddd05ff513d6b0dac113b51f89203c352'
TRIO='6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c'
TEMPLATE='ad96cf9205f8c56ec23c45ef1260b4afdff12afaafd5d8ff3dd05de5dafcec9d'
SCOPE=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
LIBS=('numpy','h5py')
INNER=('scoring_entries','access_io','f3_inputs','mtr_binding','preconditions',
       'order_gate','packing_gate','registered_scores','wfledger','wfledger.scoring',
       'wfledger.storage','wfledger.history','wfledger.ledger','wfledger.radii','wfledger.packing')
OUTER=('cl149_gate','cl131','cl131.common','cl131.scoring')
NINE=('python','header','numpy','native','numpy.METADATA','numpy.RECORD',
      'h5py','h5py.METADATA','h5py.RECORD')


def need(test, key):
    if not test:
        raise ValueError(key)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def encode(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False,
                       ensure_ascii=False)+'\n').encode('utf8')


def reviewed_sources(*, base, approval, projection, documents, pins, lock, trio):
    # Projection is the coordinator's independently pinned reading of the documents.
    # The three roles may refer to one original if it attests all three.
    roles={'installation','gate_release','deployment'}
    need(set(pins)=={'base','approval','projection'} and set(documents)==roles,'roles')
    keys={'scope','host','alias','versions','files','gate_size','documents'}
    for key,raw in [('base',base),('approval',approval),('projection',projection)]:
        need(type(raw) is bytes and raw and sha(raw)==pins[key],key+' pin')
    need(len(set(pins.values()))==3,'no self reference')
    a,b,c=map(json.loads,(base,approval,projection))
    need(encode(c)==projection and set(c)==keys and set(c['documents'])==roles,'projection')
    for role in sorted(roles):
        buf=documents[role]
        need(type(buf) is bytes and buf.strip() and sha(buf)==c['documents'][role]
             and sha(buf) not in pins.values(),'unverified source '+role)
    need(b['deployment_sha256']==c['documents']['deployment'],'deployment binding')
    need(c['scope']==a['scope']==SCOPE and type(c['scope']['seed']) is int,'scope')
    need(c['host']==a['host']==lock['host'] and c['alias']==lock['alias']
         and a['python']['path']==lock['python'],'host or alias')
    need(c['versions']==a['versions'] and set(c['versions'])=={'python',*LIBS},'versions')
    files=c['files']
    need(set(files)=={*NINE,*OUTER},'thirteen files')
    need(set(a['modules'])=={*LIBS,*OUTER} and
         set(a['installation'])==set(NINE)-{'python',*LIBS},'base records')
    observed=dict(a['modules'],python=a['python'],**a['installation'])
    for k in (*NINE,*OUTER):
        rec=files[k]
        need(rec==observed[k] and set(rec)=={'path','real','sha256'}
             and rec['path']==rec['real'],k+' correspondence')
    need(set(trio)==set(OUTER[1:]) and all(files[k]==trio[k] for k in trio),'CL131')
    g=files['cl149_gate']
    need(type(c['gate_size']) is int and
         [g['path'],c['gate_size'],g['sha256']]==lock['external']['cl149_gate'],'gate release')
    return dict(source_pin=pins['projection'],native=files['native'])


def compose(template,live,files,env,proof):
    # Reuse the first five shell lines, seven old buffers, and the original witness.
    need(sha(template)==TEMPLATE and sha(live)==EXT,'program drift')
    old=b'        files, envelope = __P06_PAYLOAD__\n        frame=observe(files,envelope)\n'
    need(template.count(old)==1,'template')
    payload=ascii((files,env,proof,live)).encode('ascii')
    need(b'\n' not in payload and b'\r' not in payload and b'__P06_PAYLOAD__' not in payload,'literal')
    replacement=(b'        files, envelope, proof, live = '+payload+
       b"\n        extra=original('soft06_live',live,'"+EXT.encode('ascii')+b"')\n"+
       b'        prior=observe(files,envelope)\n        frame=extra.collect(prior,envelope,proof)\n')
    return template.replace(old,replacement).replace(b"'sibling_unverified'",b"'software_unverified'")


def render(*, binder, inputs, live, local_three, base, approval, projection, documents, pins):
    """Return review bytes only. No actual records, user input or network reads here."""
    need(sha(binder)==BIND and sha(local_three)==TRIO and sha(live)==EXT,'fixed PC code')
    orig=ModuleType('bind29k')
    exec(compile(binder,'bind29k.py','exec',dont_inherit=True),orig.__dict__)
    env=orig.verified(inputs,base,approval,pins['base'],pins['approval'])
    (row,)=[s for s in local_three.decode('utf-8-sig').splitlines()
            if s.startswith('INDEPENDENT_LOCAL_3 ')]
    proof=reviewed_sources(base=base,approval=approval,projection=projection,documents=documents,
             pins=pins,lock=orig.definitions(inputs).LOCK,trio=json.loads(row.split(' ',1)[1]))
    seven={k:inputs[k] for k in orig.MODULES}
    return compose(inputs[orig.TEMPLATE],live,seven,env,proof)


def validate_frame(actual, pins, env_pin):
    expected=dict(kind='SOFTWARE_ONLY_06',scope=SCOPE,loaded=list(LIBS+INNER+OUTER),
        native='numpy._core._multiarray_umath',same_process=True,scoring_process_attested=False,
        authorized=False,env_pin=env_pin,review_sha256=pins['approval'],
        base_stdout_sha256=pins['base'],source_pin=pins['projection'])
    need(actual==encode(expected),'exact frame')
    return 'SOFTWARE_ONLY_06'


def accept(actual, submitted, meta, wrapper_rc, **sources):
    """Check the independent original wrapper records for this exact candidate only.
    The slot, record number, timing and prior approval remain external checks.
    """
    want=render(**sources)
    need(type(wrapper_rc) is int and wrapper_rc==0 and meta['host']=='10.4.42.241'
         and type(meta['rc']) is int and meta['rc']==0 and submitted==want
         and meta['request_sha256']==sha(want) and meta['stdout_sha256']==sha(actual)
         and meta['stderr_sha256']==sha(b''),'transport')
    env_pin=sha(encode(json.loads(sources['approval'])['environment']))
    return validate_frame(actual,sources['pins'],env_pin)
