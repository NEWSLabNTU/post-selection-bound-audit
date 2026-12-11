"""Run the four preregistered CL812 preparation checks. Only the F3 children open their private synthetic H5."""
import json
import re
import shutil
from hashlib import sha256
from pathlib import Path

from cl131.common import BlindRefused, check_split
from wfledger.storage import file_sha
from rehearse import BUNDLE, ROOT, invoke, new, read, ref, stamp_input
from f3_inputs import gate, require
from preconditions import ledger_from

prod = Path('/home/thsxw/cl812_s06_production_01')
trial = ROOT/'s08_trial_01'
inputs = read(prod/'input_receipts.json')


def check(label, actual, expected):
    print('CHECK', label, 'expected', expected, 'observed', actual, flush=True)
    require(actual == expected, label)


def mutated(src, dst):
    raw = bytearray(src.read_bytes())
    raw[-1] ^= 1
    with dst.open('xb') as f:
        f.write(raw)


def registration():
    plan = prod/'wayformer_plan_v1_0.md'
    expected = inputs['plan_sha256']
    check('registration file', file_sha(plan), expected)
    bad = trial/'single_byte_plan.md'
    mutated(plan, bad)
    # This negative-only argument points exclusively to damaged bytes; it is never written as an unlock.
    purpose = 'minimum_usability_gate'
    mock = dict(registration_path=str(bad), registration_sha256=expected, purpose=purpose,
                phrase=f'DEV-UNBLIND:{purpose}:{expected}', constructed=True)
    try:
        check_split('dev', purpose, mock)
    except BlindRefused as exc:
        check('registration negative', 'registration file missing or SHA differs' in str(exc), True)
    else:
        raise AssertionError('single-byte registration accepted')
    return dict(registration=ref(plan), modified_sha256=file_sha(bad), gate='registration file missing or SHA differs')


def a1():
    old = read(ROOT/'full_run_01/A1.request.json')
    req = {k:old[k] for k in ('formal','cache','f3_inputs')}
    req['split'] = 'dev'
    invoke(prod, 'A1', 'a1', stamp_input(req, prod, 'A1'))
    path = prod/'A1.primary/A1.json'
    receipt = read(path)
    for key in ('identities_sha256', 'eval_windows'):
        check('production A1 '+key, receipt[key], inputs['a1'][key])
    bound = read(req['f3_inputs']['path'])
    name, sha = bound['files']['matched']
    bad = trial/'matched_one_byte.csv'
    mutated(Path(name), bad)
    bound['files']['matched'] = [str(bad), sha]
    req['f3_inputs'] = new(trial/'mismatched_inputs.json', bound)
    invoke(trial,'bad_matched','a1',stamp_input(req,trial,'bad_matched'),False)
    reason=read(trial/'bad_matched.launch.json')['stderr'].splitlines()[-1]
    check('matched rejection', reason, 'ValueError: F3 source changed: matched')
    check('bad A1 output', (trial/'bad_matched.primary').exists(), False)
    return dict(receipt=ref(path),identities_sha256=receipt['identities_sha256'],eval_windows=receipt['eval_windows'],
                matched_rejection=reason,formal=old['formal'],cache=old['cache'])


def mapping(wanted, rows):
    by_key={}
    for row in rows:
        key=str(row['scenario_id']),str(row['center_objects_id'])
        if key in wanted:
            require(key not in by_key,'ambiguous required identity')
            group=row['group_name']
            require(isinstance(group,str) and group and '/' not in group and not group.startswith('.'),'invalid group')
            by_key[key]=group
    require(by_key.keys()==wanted.keys(),'missing required provenance row')
    require(len(set(by_key.values()))==len(wanted),'repeated group')
    return {wanted[k]:v for k,v in by_key.items()}


def groups(formal):
    binding=read(BUNDLE/'dev_bindings.json')['provenance']
    side=Path(binding['path'])
    require(side.name=='provenance.jsonl','unregistered sidecar name')
    receipt=side.with_name('build_receipt.json')
    check('build receipt',file_sha(receipt),inputs['build_sha256'])
    built=read(receipt)
    check('receipt H5 identity',built['h5']['sha256'],inputs['h5_sha256'])
    check('receipt sidecar reference',built['provenance_jsonl'],binding)
    check('live sidecar',file_sha(side),inputs['sidecar_sha256'])
    # Read only the manifest, ledger identities and sidecar metadata to construct the production mapping.
    source=read(BUNDLE/'S03_INPUTS.json')
    manifest_path,expected=source['files']['scene_manifest']
    check('scene manifest',file_sha(manifest_path),expected)
    manifest=gate.CB.read_manifest(manifest_path)
    ledger=ledger_from(formal,'formal')
    wanted={}
    for meta in ledger.windows:
        key=meta['key']
        entry=manifest[key['recording_id'],key['anchor_us']]
        identity=str(entry['scenario_id']),str(key['center_id'])
        require(identity not in wanted,'repeated ledger identity')
        wanted[identity]=meta['window_id']
    check('required unique windows',len(set(wanted.values())),2915)
    with side.open(encoding='utf-8') as f:
        rows=[{k:r[k] for k in ('scenario_id','center_objects_id','group_name')} for r in map(json.loads,f)]
    good=mapping(wanted,rows)
    check('groups',len(good),2915)
    check('window membership',set(good)==set(wanted.values()),True)
    chosen=next(iter(wanted))
    changed=[r for r in rows if (str(r['scenario_id']),str(r['center_objects_id']))!=chosen]
    check('removed source rows',len(rows)-len(changed),1)
    try:
        mapping(wanted,changed)
    except ValueError as exc:
        check('map rejection',str(exc),'missing required provenance row')
    else:
        raise AssertionError('incomplete mapping accepted')
    return dict(groups=new(prod/'groups.json',good),windows=len(good),unique_groups=len(set(good.values())),
                source_rows=len(rows),provenance=binding,build_receipt=ref(receipt),build_batch=built['batch_id'],
                model=built['model'],build_pid=built['pid'],base_writer_sha256=built['provenance_base_sha256'],
                h5_sha256=built['h5']['sha256'],omitted_window=wanted[chosen])


def marked_headings(raw):
    # Independent oracle: separately inspect the original top index and the ordinal in each entry heading.
    first_entry=raw.index(b'\n## ')
    index=[int(x) for x in re.findall(rb'(?m)^\|\s*(\d+)\s*\|',raw[:first_entry])]
    entries=list(re.finditer(r'(?m)^#{1,6}\s+第\s*(\d+)\s*条'.encode(),raw))
    return index,entries


def log_test(name, log_data, expected):
    folder=trial/name
    folder.mkdir()
    previous=ROOT/'paired_run_01'
    src=read(previous/'F3.launch.json')['request']
    check(name+' request SHA',file_sha(src['path']),src['sha256'])
    req=read(src['path'])
    require(req['split']=='synthetic' and Path(req['h5_path'])==previous/'synthetic.h5','wrong synthetic fixture')
    fixture=previous/'synthetic.h5'
    require(fixture.resolve()==fixture and fixture.is_file() and fixture.stat().st_nlink==1,'not a private fixture')
    check(name+' synthetic H5',file_sha(req['h5_path']),req['h5_sha256'])
    dst=folder/'synthetic.h5'
    shutil.copyfile(req['h5_path'],dst)
    log=folder/'ACCESS_LOG.md'
    with log.open('xb') as f:f.write(log_data)
    req.update(run_root=str(folder),h5_path=str(dst),log=str(log))
    check(name+' initial log',file_sha(log),sha256(log_data).hexdigest())
    for key in ('B10','RANK'):
        ref0=req['receipts'][key]
        check(name+' '+key,file_sha(ref0['path']),ref0['sha256'])
        shutil.copyfile(ref0['path'],folder/(key+'.json'))
        req['receipts'][key]=ref(folder/(key+'.json'))
    purpose='minimum_usability_gate'
    old=req['unlocks'][purpose]
    check(name+' mock unlock',file_sha(old['path']),old['sha256'])
    fake=read(old['path'])
    require(fake['constructed'] and Path(fake['registration_path']).parent==previous,'invalid synthetic registration')
    tmp=folder/'fixture_registration.json'
    shutil.copyfile(fake['registration_path'],tmp)
    check(name+' mock registration',file_sha(tmp),fake['registration_sha256'])
    fake['registration_path']=str(tmp)
    req['unlocks']={purpose:new(folder/'fixture_gate.json',fake)}
    invoke(folder,'F3','f3',stamp_input(req,folder,'F3'))
    after=log.read_bytes()
    check(name+' prefix preserved',after.startswith(log_data),True)
    added=after[len(log_data):].decode('utf-8')
    lines=added.strip().splitlines()
    check(name+' heading',lines[0],f'## 第 {expected} 条（CL812，{purpose}）')
    events=[json.loads(line) for line in lines[1:]]
    check(name+' sequence',[(r['number'],r['event']) for r in events],
          [(expected,'reserved_before_open'),(expected,'closed')])
    access=read(folder/'F3.primary/ACCESS.json')
    check(name+' opened synthetic', (access['opened'],access['usable'],access['h5_sha256']),
          (True,True,req['h5_sha256']))
    return dict(number=expected,added=added,initial_sha256=sha256(log_data).hexdigest(),
                final_sha256=file_sha(log),access=ref(folder/'F3.primary/ACCESS.json'))


def numbering():
    src=trial/'log_snapshot.md'
    check('snapshot',file_sha(src),inputs['log_sha256'])
    raw=src.read_bytes()
    index,entries=marked_headings(raw)
    maximum=max(index+[int(m[1]) for m in entries])
    check('independent maximum',maximum,inputs['maximum'])
    base=log_test('number_base',raw,maximum+1)
    highest=next(m for m in entries if int(m[1])==maximum)
    changed=raw[:highest.start(1)]+str(maximum+1).encode()+raw[highest.end(1):]
    variant=log_test('number_variant',changed,maximum+2)
    return dict(snapshot_sha256=file_sha(src),maximum=maximum,modified_maximum=maximum+1,base=base,variant=variant)


if __name__=='__main__':
    result={'registration':registration(),'a1':a1()}
    result['map']=groups(result['a1']['formal'])
    result['log']=numbering()
    dest=new(prod/'PREPARATION.json',result)
    print('RECEIPT',dest['sha256'],flush=True)
    print('RESULT_JSON',json.dumps(result,ensure_ascii=False,sort_keys=True),flush=True)
