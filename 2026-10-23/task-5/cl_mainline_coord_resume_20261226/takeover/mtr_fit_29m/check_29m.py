"""One offline exercise. No import from the original project."""
from pathlib import Path
import copy
import json
import platform
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prepare_29m as p

counts = [0,0]
def expect(label, got, wanted):
    print(label,'observed=',repr(got),'expected=',repr(wanted),flush=True)
    if type(got)!=type(wanted) or got!=wanted:
        raise AssertionError(label)
    counts[0]+=1


def reject(label, action, tag):
    got = 'unrejected'
    try:
        action()
    except p.Stop as exc:
        got = str(exc)
    expect(label,got,tag)
    counts[1]+=1


def toy(a):
    h = p.pin
    profile = copy.deepcopy(a['profile'])
    profile.update(features_sha256=h('feature'), folds_sha256=h('folds'),cache_sha256=h('cache'))
    lock = {'seeds':{}}
    x = dict(test=True,profile=profile,lock=lock,designated={},identity={},receipts={},
             input_list_sha256=h('list'), header=h('assembled'),slices=[h(i) for i in range(3)],
             shared={key:h(key) for key in p.SIX},reports={m:h(m) for m in p.MODES},unlock=h('fake'),
             references={},assets={},own={})
    for label,mean,entry in zip(p.SEEDS,(123.0,211.0,322.25),profile['seeds']):
        x['designated'][label] = dict(run_id='toy-'+label,checkpoint_sha256=h('cp'+label))
        x['identity'][label] = dict(packing='formal', scientific_ledger=True,batch_size=128,
            cache_sha256=h('cache'), model=dict(seed=int(label),**x['designated'][label]))
        ledger = h(['index',h(x['identity'][label])])
        rec = dict(ledger_sha256=ledger,status='passed',actions_sha256=h('A'+label), windows_sha256=h('W'+label))
        x['receipts'][label] = rec
        entry.update(ledger_sha256=ledger,receipt_sha256=h(rec))
        lock['seeds'][label] = dict(formal_sha256=ledger, receipt=dict(sha256=h(rec)),
            mean_mm=mean, mean_mm_repr=repr(mean), second_path_mean_mm_repr=repr(mean),
            actions=dict(sha256=rec['actions_sha256']), windows=dict(sha256=rec['windows_sha256']))
        assets = {arm:dict(weights=h([arm,label,1]),standardizer=h([arm,label,2])) for arm in p.ARM[1:]}
        x['assets'][label] = assets
        own = {arm:dict(chosen=h([label,arm]),**{k+'_file_sha256':v for k,v in assets.get(arm,{}).items()})
               for arm in p.ARM}
        x['own'][label] = own
        x['references'][label] = copy.deepcopy(own)
    # (123 + 211 + 322.25) / 300 = 35 / 16, exactly representable.
    d = 35/16
    lock.update(delta_mtr_mm=d,delta_mtr_mm_repr=repr(d))
    profile.update(delta_mm=d,delta_lock_sha256=h(lock))
    for stage in p.STAGES:
        auth = copy.deepcopy(a['stages'][stage]['authority'])
        raw = b''
        for k in auth['access_reservations']:
            payload = (stage+'/'+k).encode()
            auth['access_reservations'][k] = dict(byte_offset=len(raw),byte_count=len(payload),
                                                  record_sha256=p.digest(payload))
            raw += payload
        auth.update(profile_sha256=h(profile),access_snapshot_sha256=p.digest(raw),approved=True)
        x[stage] = dict(snapshot=raw,authority=auth,exit=0)
    x['convert']['receipt'] = dict(label_header_sha256=x['header'],slice_header_sha256=x['slices'].copy())
    x['fit']['authority'].update(label_header_sha256=x['header'],unlock_sha256=x['unlock'])
    x['fit']['receipt'] = dict(modes={m:dict(delta_mm=d,delta_source=repr(d),report_sha256=x['reports'][m])
                                            for m in p.MODES},
                               six_equal={m:dict(x['shared']) for m in p.MODES[1:]})
    return x


def separate(x,b):
    jobs = copy.deepcopy(b['jobs'])
    h = p.pin
    for s,e in zip(p.SEEDS,x['profile']['seeds']):
        j = jobs[s]
        j['code'] = h('mock-code')
        j['launch_id'] = 'toy'+s
        c = j['binding']
        c['mode'] = 'offline-test'
        c['inputs'].update(features_manifest_sha256=h('feature'),folds_csv_sha256=h('folds'),
                           cache_index_sha256=h('cache'),ledger_header_sha256=h(x['identity'][s]),
                           ledger_index_sha256=e['ledger_sha256'],input_list_sha256=h('list'),**x['designated'][s])
        c['labels'].update(kind='none',h5_sha256=h('imaginary-H5'))
        j['release'].update(binding_sha256=h(c),code_manifest_sha256=j['code'],
                            synthetic_release_token=h([s,h(c),j['code']]))
        j.update(handoff=h('handoff'+s),exit=0,seal_confirmed=True)
        j['receipt'] = dict(status='SUCCESS',exit_status=0,system=int(s),binding_sha256=h(c),
            code_manifest_sha256=j['code'],launch_id=j['launch_id'],nonfinite_flag=0,
            h5_sha256=h('imaginary-H5'),handoff_sha256=j['handoff'],
            fold_counts_days_recordings_windows_replaceable=copy.deepcopy(c['expected_fold_counts']),
            input_sha256={k:c['inputs'][k+'_sha256'] for k in p.ROLES})
    return jobs


def change(inp, path, value):
    d = copy.deepcopy(inp)
    target = d
    for key in path[:-1]:
        target = target[key]
    if value is None:
        del target[path[-1]]
    else:
        target[path[-1]] = value
    return d


def run():
    print('Offline synthetic only |', platform.python_version(), 'no model, data, remote or launch',flush=True)
    for name in ('ACCEPTANCE_29M.txt','prepare_29m.py','check_29m.py'):
        print('PRE',name,p.digest((p.HERE/name).read_bytes()),flush=True)
    a,b = p.build('first'),p.build('final')
    expect('A stage code members',len(a['source_subset']),42)
    expect('A ordered final code members',len(b['reference_only_code']),42)
    print('A original final code order digest',b['reference_only_source_digest'])
    expect('A modes',p.fixed(p.R1,p.STEM+'bound_launch_r4.py','MODES'),p.MODES)
    expect('A seeds',p.fixed(p.R1,p.STEM+'bound_launch_r4.py','SEEDS'),p.IDS)
    expect('A scale guard',p.fixed(p.R1,p.STEM+'bound_launch_r4.py','DELTA'),None)
    expect('A final real guard group',p.fixed(p.R3,'cl449/realbind.py','GROUPS_SHA256'),None)
    expect('A receipt inputs',p.fixed(p.R3,'cl449/receipt.py','INPUT_KEYS'),p.ROLES)
    for stage in p.STAGES:
        wrapper = (p.R1/a['stages'][stage]['wrapper']).read_text()
        expect('A '+stage+' entry',('stage_wrapper_r2 '+stage+' "$@"') in wrapper,True)
    app = p.EXEC/'mtr_apply_20261212/r3/code/mtr_apply.py'
    expect('A consumer',p.digest(app.read_bytes()),'628121b392f1b7cdcd201ffbaa26823c5edc5257a3e3de057cf112282837a2c1')
    expect('A application gate',p.fixed(app.parent,app.name,'REAL'),None)
    reject('A manifest swapped',lambda:p.manifest(p.R1/'RUNTIME_SHA256.txt','0'*64),'software manifest')
    for key,packet in (('first',a),('final',b)):
        expect('B '+key+' unissued',packet['launch_allowed'],False)
        expect('B '+key+' real launch denied',p.cli([key,'real','order']),2)
        expect('B '+key+' serialize',p.encode(json.loads(p.encode(packet)))==p.encode(packet),True)
    expect('B separate authorizations',[a['stages'][s]['authority']['approved'] for s in p.STAGES],[None]*2)
    expect('B no final release',[j['release']['phrase'] for j in b['jobs'].values()],[None]*3)
    x = toy(a)
    s = p.SEEDS[0]
    expect('C exact three-seed scale',p.check_scale(x),35/16)
    before = p.test_first(x)
    expect('D fresh load of conversion and comparisons',before['delta_lock_sha256'],p.pin(x['lock']))
    jobs = separate(x,b)
    expect('E-F consistent closure',p.test_final(x,before,jobs),
           dict(heldout_release=False,stage='offline-test',systems=3))
    cases = [
        ('seed order',('profile','seeds',2),None),
        ('packing',('identity',s,'packing'),'certificate'),
        ('checkpoint',('identity',s,'model','checkpoint_sha256'),x['designated'][p.SEEDS[1]]['checkpoint_sha256']),
        ('score link',('profile','seeds',0,'ledger_sha256'),'0'*64),
        ('scale',('profile','delta_mm'),2.188),('scale',('profile','delta_mm'),str(35/16)),
        ('lock',('lock',),None), ('stage',('convert','authority','stage'),'fit'),
        ('reservation',('fit','authority','access_reservations','own','record_sha256'),'0'*64),
        ('exit convert',('convert','exit'),1), ('exit fit',('fit','exit'),3),
        ('conversion',('convert','receipt','label_header_sha256'),'0'*64),
        ('fit linkage',('fit','authority','label_header_sha256'),'0'*64),
        ('mode',('fit','receipt','modes','own','report_sha256'),None),
        ('shared files',('fit','receipt','six_equal','loso_mean',p.SIX[-1]),'0'*64),
        ('reference',('references',s,'H_cv'),None),('assets',('assets',s,'P_del','weights'),'0'*64)
    ]
    for tag, path, value in cases:
        reject('C-D-E '+str(path),lambda:p.test_first(change(x,path,value)),tag)
    reject('E previous stage',lambda:p.test_final(x,{},jobs),'previous')
    for tag,path,value in [
        ('inputs',('binding','inputs','folds_csv_sha256'),'0'*64), ('system',('binding','system'),p.IDS[1]),
        ('release',('release','binding_sha256'),'0'*64), ('receipt',('receipt','status'),'FAILED'),
        ('receipt',('receipt','handoff_sha256'),'0'*64), ('closure',('exit',),3),
        ('receipt',('receipt',),None), ('closure',('seal_confirmed',),False)
    ]:
        reject('E-F '+str(path),lambda:p.test_final(x,before,change(jobs,(s,)+path,value)),tag)
    for key,packet in (('first',a),('final',b)):
        expect('B emit '+key,p.cli([key]),0)
        expect('B readback '+key,p.digest((p.HERE/(key+'.unissued.json')).read_bytes()),p.pin(packet))
    for name in ('ACCEPTANCE_29M.txt','prepare_29m.py','check_29m.py'):
        print('POST',name,p.digest((p.HERE/name).read_bytes()))
    print('PASS checks',counts[0],'planned rejections caught as Stop',counts[1],
          'plus two denied CLI calls. No execution rights.')


if __name__=='__main__':
    run()
