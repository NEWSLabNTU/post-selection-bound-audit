from inputs import W,read,eq,sha,json,sys
import hashlib,numpy as np
from collections import Counter
paths,b=read(142)
def ref(i):return {'path':paths[i],'sha256':sha(b[i])}
state=json.loads(b[3])
eq('freeze',state['freeze'],ref(7))
f=json.loads(b[7])['files']
for i,k in enumerate(['manifest','roots_record','train_roots'],8):eq(k,f[k],ref(i))
eq('state.f20',state['frozen']['manifest_sha256'],sha(b[8]))
eq('state.roots',state['frozen']['roots_sha256'],sha(b[9]))
roots=json.loads(b[10])
counts={r['root_id']:r['h_count'] for r in roots}
eq('per_root',counts,state['frozen']['per_root'])
eq('artifacts',[(r['root_id'],r['artifact_sha256']) for r in roots],[(r['root_id'],r['artifact_sha256']) for r in json.loads(b[9])['roots']])
entry=W/'entry'
sys.path.insert(0,str(entry))
lines=b[8].splitlines(keepends=True)
eq('total',len(lines),sum(counts.values()))
eq('unique',len(set(lines)),len(lines))
eq('state rows',state['frozen']['rows'],len(lines))
print('numpy',np.__version__)
for i,seed in enumerate([20261006,20261007,20261008]):
    rid=f'formal-s{seed}-v1'
    doc=json.loads(b[i])
    for name,digest in doc['fields']['entry_code_sha256']['value'].items():
        if name in ('entry_config.py','entry_checkpoint.py','entry_samples.py','train_entry.py','entry_determinism.py'):
            eq(name,sha((entry/name).read_bytes()),digest)
    import entry_config,entry_checkpoint
    import posixpath,types,entry_stop
    eq('entry_stop.py',sha((entry/'entry_stop.py').read_bytes()),doc['fields']['entry_code_sha256']['value']['entry_stop.py'])
    entry_config.os=entry_stop.os=types.SimpleNamespace(path=posixpath,sep='/')
    v=entry_config.resolve(doc,'train')
    eq('identity',(v['run_identity'],v['seed'],v['run_phase']),(rid,seed,'formal'))
    for key in ['launch_records','runs']:
        s=state[key][rid]
        eq(key,(s['config'],s['config_sha256'],s['seed']),(paths[i],sha(b[i]),seed))
    eq('train done',(s['state'],s['result']['exit_code']),('finished',0))
    eq('f20 config',v['frozen_h_manifest'],ref(8))
    eq('frozen roots',v['frozen_root_record'],ref(9))
    eq('training roots match',v['train_roots']==roots,True)
    lineage=[json.loads(r) for r in b[i+4].splitlines()]
    start=lineage[0]
    eq('launch',(start['kind'],start['mode'],start['root_id']),('run_start','train',rid))
    eq('binding_config',entry_checkpoint.binding_config_sha256(v),start['binding_config_sha256'])
    eq('one chain',all(r['run_id']==start['run_id'] and r['root_id']==rid and r['branch_id']==start['branch_id'] for r in lineage),True)
    eq('terminal',(lineage[-1]['kind'],lineage[-1]['epoch']),('checkpoint_complete',s['result']['completed_epochs']))
    rng=np.random.RandomState(v['data_order_seed'])
    h=hashlib.sha256()
    pos=0
    for root in roots:
        n=root['h_count']
        part=lines[pos:pos+n]
        pos+=n
        rng.shuffle(part)
        h.update(b''.join(part))
    print(rid,'data order seed',v['data_order_seed'],'terminal ckpt',lineage[-1]['checkpoint_sha256'])
    eq('ordered manifest',h.hexdigest(),start['manifest_sha256'])
print('All three bound. Member key format follows.')
pos=0
for root in roots:
    n=root['h_count']
    rows=lines[pos:pos+n]
    pos+=n
    print('example',rows[0],rows[-1])
    eq(root['root_id'],all((r['artifact_sha256'],r['root_id'],r['h5_name'])==(root['artifact_sha256'],root['root_id'],'0.h5') for r in map(json.loads,rows)),True)
print('END')
