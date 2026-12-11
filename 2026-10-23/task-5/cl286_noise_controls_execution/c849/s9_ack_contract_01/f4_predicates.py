"""Pure checks of saved F4 witness records; rejection controls alter only in-memory copies."""
from copy import deepcopy
import hashlib
import json

ORDER=['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]
PINS={
    '11':('eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed','d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f'),
    '12':('b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611','92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d')}
ID=('run_id','freeze_sha256','bindings_sha256','mode')
def require(ok,label):
    if not ok:raise ValueError(label)
def canonical_hash(value):
    return hashlib.sha256((json.dumps(value,ensure_ascii=False,sort_keys=True,allow_nan=False,indent=2)+'\n').encode()).hexdigest()

def prepared_sources(case,source,info):
    expected = PINS['11' if case == 'F4old' else '12']
    required = ('cl286_truth.py', 'cl286_runtime.py', 'manifest.json')
    members = info['members']
    results = {'source_set': set(source) == set(required), 'case': info['case'] == case}
    for name in required:
        value = source.get(name)
        results[name] = (isinstance(value, str) and len(value) == 64
                         and members.get('amendment04/' + name) == value)
    results['candidate'] = (source.get(required[0]), source.get(required[1])) == expected
    return results

def check(CT,case,row,prev,status,count,gen,logbytes,initial,info):
    t=row['terminal'];l=row['launch'];r=row['roles']
    expected=PINS['11' if case=='F4old' else '12']
    require(tuple(row['source'][p] for p in ('cl286_truth.py','cl286_runtime.py'))==expected,'bound revision')
    require(all(prepared_sources(case,row['source'],info).values()),'prepared sources')
    require(l['generation']==t['generation']==gen and t['status']==status,'generation disposition')
    require((t['run_id'],t['mode'],t['freeze_sha256'],t['bindings_sha256'])==
            ('truth_run_01','truth',info['freeze_sha256'],info['bindings_sha256']) and all(l[k]==t[k] for k in ID),'generation identity')
    require(row['spawns']==ORDER[:count],'spawn sequence')
    require(CT.last_number(logbytes)==initial+count,'desktop log prefix')
    expected_crosses=(6 if count==15 else 1 if case=='F4c' and gen==2 else 0)
    require(row['crosses']==['cross_%d.completed.json'%i for i in range(1,expected_crosses+1)],'cross checkpoints')
    if prev:
        require(t['generation']==prev['terminal']['generation']+1,'generation continuity')
        require(l['request']!=prev['launch']['request'],'generation nonce')
        for role in prev['spawns']:
            require(r[role]==prev['roles'][role],'unchanged prefix')
        recovered=[o['role'] for o in row['observations'] if o['kind']=='recovered' and o['generation']==gen]
        require(recovered==([] if case=='F4e' and gen==2 else prev['spawns']),'recovery sequence')
    for i,role in enumerate(ORDER):
        evidence=r[role]
        if i>=count:
            require(not any(evidence[k] for k in ('draft','opened','actual','interrupted','acknowledged','envelope','ack')),'unused evidence')
            continue
        require(evidence['status']=='completed' and evidence['opens']==evidence['closes']==1,'completed receipt')
        p=evidence['payload'];env=evidence['envelope_record'];ack=evidence['ack_record'];dur=evidence['acknowledged_record']
        require(evidence['actual']==canonical_hash(p)==env['payload_sha256'] and env['payload']==p,'original payload binding')
        require(all(env[k]==t[k] for k in ID) and env['role']==p['role']==role and env['sequence']==i+1,'envelope identity')
        require(all(ack[k]==env[k] for k in (*ID,'role','sequence','payload_sha256')),'response binding')
        require(dur.get('freeze_sha256')==t['freeze_sha256'],'durable freeze identity')
        require(dur.get('bindings_sha256')==t['bindings_sha256'],'durable bindings identity')
        require(dur.get('role')==role,'durable role identity')
        require(isinstance(ack.get('acknowledgement'),dict) and
                ack['acknowledgement']==dur.get('acknowledgement'),'durable acknowledgement')
        require(ack['acknowledgement']==CT.existing_receipt(logbytes,p),'desktop log linkage')
        require(ack['acknowledgement'].get('number')==initial+i+1,'acknowledgement order')
        require(all(evidence[name]==canonical_hash(doc) for name,doc in [('envelope',env),('ack',ack),('acknowledged',dur)]),'data hashes')
    if status=='capacity_refused' or case=='F4old':
        target='STAGE' if case=='F4e' and gen==2 else 'B2' if case=='F4c' and gen==2 else 'A3'
        function='run' if case=='F4old' else 'require_role_capacity'
        low=[o for o in row['observations'] if o['kind']=='low' and o['generation']==gen and o['role']==target and o['function']==function]
        require(bool(low),'scheduled refusal observed')
        if case=='F4b' and gen==1:
            a=r['A2']
            require(len(a['three'])==3 and min(a['three'])>0 and sum(a['three'])<=64*2**20,'three-file budget')
            require(a['raw']['status']=='not_written','optional writer status')
            require(all(o.get('pre_refusal_a2')=={k:a[k] for k in ('acknowledged','ack','envelope')} for o in low),'response existed before refusal')
    if case=='F4d':
        if gen==1:
            require(row['partial_digest'] is not None and len(row['attempt_digests'])==1 and row['cross1'] is None,'retained partial')
        if gen==2:
            require(row['archive_digests']==[prev['partial_digest']] and row['partial_digest'] is None,'archive identity')
            require(len(row['attempt_digests'])==2 and row['attempt_digests'][0]==prev['attempt_digests'][0]
                    and row['cross1']['attempt_sha256']==row['attempt_digests'][1] and row['cross1']['adopted'] is False,'redone cross')
    require(bool(row['exit_checks']) and not any(row['exit_checks'][-1].values()),'owned processes exited')

def controls(CT,case,row,prev,status,count,gen,logbytes,initial,info):
    tests=[]
    def rejected(label,change,which=None):
        sample=deepcopy(row);change(sample)
        try:check(CT,case,sample,prev,status,count,gen,logbytes,initial,info)
        except ValueError as exc:
            require(str(exc)==(which or label),'control rejected at different predicate: '+str(exc))
            tests.append(dict(control=label,expected=which or label,observed=str(exc)))
        else:raise AssertionError('control accepted: '+label)
    if gen==1:
        rejected('bound revision',lambda x:x['source'].__setitem__('cl286_truth.py',PINS['12' if case=='F4old' else '11'][0]))
        rejected('completed receipt',lambda x:x['roles']['A1'].__setitem__('status','stopped'))
        rejected('unused evidence',lambda x:x['roles'][ORDER[count]].__setitem__('opened','f'*64))
    if case=='F4b' and gen==1:
        rejected('three-file budget',lambda x:x['roles']['A2']['three'].__setitem__(0,64*2**20+1))
        rejected('response binding',lambda x:x['roles']['A2']['ack_record'].__setitem__('payload_sha256','0'*64))
        rejected('response existed before refusal',lambda x:next(o for o in x['observations'] if o.get('role')=='A3' and o['kind']=='low').pop('pre_refusal_a2'))
    if prev:
        rejected('generation disposition',lambda x:x['terminal'].__setitem__('generation',gen+1))
        rejected('spawn sequence',lambda x:x['spawns'].append('A1'))
        rejected('unchanged prefix',lambda x:x['roles']['A1'].__setitem__('reference_digest','0'*64))
    if case=='F4d' and gen==2:
        rejected('archive identity',lambda x:x.__setitem__('archive_digests',[]))
        rejected('redone cross',lambda x:x['cross1'].__setitem__('adopted',True))
    if case=='F4e' and gen==2:
        rejected('false successful refusal',lambda x:x['terminal'].__setitem__('status','completed'),'generation disposition')
    return tests
