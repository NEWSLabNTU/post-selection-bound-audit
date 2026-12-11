"""Assertions over independent launcher subprocesses and the registered Stage A oracle."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import tempfile

import h5py
import numpy as np
from wfledger import scoring as stage
from wfledger.storage import canonical, file_sha

from f3_inputs import require
from preconditions import ledger_from
from rehearse import BUNDLE, FILES, FORMAL_SHA, REAL_H5, invoke, new, read, ref, stamp_input
from rehearsal_faults import prediction_reader


def projections(primary):
    return {n:file_sha(primary/'formal'/n) for n in ('RECEIPT.json','ACTIONS.jsonl','WINDOWS.jsonl')}


def exercise(root, cfg, f3):
    num = 0
    local = {}
    formal = ledger_from(cfg['formal'],'formal')
    wids = [r['window_id'] for r in formal.windows]
    def refused(label, req):
        nonlocal num
        num += 1
        name = f'refuse_{num:02d}_{label}'
        log = file_sha(cfg['log'])
        invoke(root,name,'score',stamp_input(req,root,name),False)
        require(file_sha(cfg['log']) == log and not (root/(name+'.primary')).exists(),
                label+' was not refused before reservation/open')
    require(not f3['passed'] and all(not v['computable'] and v['mean_mm'] is None and v['upper_mm'] is None
                                     for v in f3['comparisons'].values()), 'four-window F3 should be noncomputable')
    refused('single_day_F3',deepcopy(cfg))
    mock = dict(f3,passed=True,constructed='构造，只供演练')
    cfg['receipts']['F3'] = new(root/'F3_constructed.json',mock)
    wrong = deepcopy(cfg)
    wrong['receipts']['F3'] = new(root/'F3_wrong_ledger.json',dict(mock,formal_sha256=FORMAL_SHA))
    refused('wrong_f3_ledger',wrong)
    wrong = deepcopy(cfg)
    wrong['h5_path'] = str(REAL_H5)
    refused('real_h5_path',wrong)
    for key in ('RANK','B10','F3','disposition'):
        for mutation in ('path','sha256'):
            bad=deepcopy(cfg)
            bad['receipts'][key][mutation] = str(root/'absent.json') if mutation=='path' else '0'*64
            refused(key+'_'+mutation,bad)
    for key in ('B10','RANK'):
        for field, value in [('scope','rehearsal'),('binding.seed',20261006),('binding.checkpoint_sha256','0'*64),
                             ('window_set_sha256','0'*64),('status','hold'),('gate','OTHER')]:
            doc=read(cfg['receipts'][key]['path'])
            branch, _, leaf = field.partition('.')
            if leaf:
                doc[branch][leaf]=value
            else:
                doc[branch]=value
            bad=deepcopy(cfg)
            bad['receipts'][key]=new(root/f'mock_{key}_{field}.json',doc)
            refused(key+'_'+field,bad)
    for field in ('formal','certificate','packing'):
        bad=deepcopy(cfg)
        bad[field]['sha256']='0'*64
        refused('digest_'+field,bad)
    # The actual 818-window rejection is checked separately after its verified copy.
    a1_bad = deepcopy(cfg)
    a1_bad['identities_sha256']='0'*64
    name='changed_a1_identity'
    before=file_sha(cfg['log'])
    invoke(root,name,'f3',stamp_input(a1_bad,root,name),False)
    require(file_sha(cfg['log'])==before,'A1 mismatch consumed access')

    def score(name, req):
        invoke(root,name,'score',stamp_input(req,root,name))
        p = root/(name+'.primary')
        counts=read(p/'READ_COUNTS.json')
        require(counts['windows']==sorted(wids) and counts['count']==len(wids),'window read counts differ')
        return p

    base=score('normal',deepcopy(cfg))
    expected=projections(base)
    require(projections(root/'normal.backup')==expected,'backup differs')
    desc=read(base/'CERTIFICATE_F3.json')
    require(desc['identities_sha256']==f3['identities_sha256'] and all(
        v==dict(computable=False,mean_mm=None,upper_mm=None) for v in desc['comparisons'].values()),'9a differs')
    for fault,marker in [('certificate_read','CERTIFICATE_FAILURE.json'),('certificate_f3','CERTIFICATE_F3_FAILURE.json'),
                         ('primary_write',None)]:
        out=score(fault,dict(deepcopy(cfg),fault=fault))
        chosen=out if marker else root/(fault+'.backup')
        require(projections(chosen)==expected,'formal output changed after '+fault)
        if marker:
            require(read(out/marker)['status']=='failed','expected side failure')
        stages=[json.loads(row)['stage'] for row in (out/'ORDER.jsonl').read_text().splitlines()]
        require(stages[0]=='formal_committed' and stages[1]=='formal_radii_completed','formal commit order')

    pack = read(FILES/'packing_receipt.json')
    investigation_root=root/'investigation'
    investigation_root.mkdir()
    import shutil
    shutil.copyfile(FILES/'DIFFERENCES.jsonl', investigation_root/'DIFFERENCES.jsonl')
    pack_ref=new(investigation_root/'packing.json',dict(pack,status='investigate',max_xy_mm=0.5,constructed=True))
    inv=new(investigation_root/'review.json',dict(status='complete',packing_sha256=pack_ref['sha256']))
    owner=new(investigation_root/'owner.json',dict(owner='rehearsal',comparison='include',
              packing_sha256=pack_ref['sha256'],investigation_sha256=inv['sha256']))
    ruling=new(investigation_root/'decision.json',dict(schema='cl788-packing-disposition-v1',packing_sha256=pack_ref['sha256'],
               formal_sha256=pack['formal_sha256'],certificate_sha256=pack['certificate_sha256'],differences_sha256=pack['differences_sha256'],
               comparison='include',reviewer='rehearsal',owner='rehearsal',rationale='synthetic receipt fixture',
               investigation=inv,owner_disposition=owner))
    good=deepcopy(cfg)
    good.update(packing=pack_ref,decision=ruling)
    good['receipts']['disposition']=new(investigation_root/'settled.json',dict(status='settled',comparison='include',
                                           decision_sha256=ruling['sha256'],packing_sha256=pack_ref['sha256']))
    p=score('investigated',deepcopy(good))
    require(projections(p)==expected,'settled include changed scores')
    bad=deepcopy(good)
    modified=read(ruling['path'])
    del modified['owner_disposition']
    bad['decision']=new(investigation_root/'missing_owner.json',modified)
    refused('no_owner',bad)
    digest_bad=deepcopy(cfg)
    digest_bad['h5_sha256']='0'*64
    invoke(root,'digest_mismatch','score',stamp_input(digest_bad,root,'digest_mismatch'),False)
    access=read(root/'digest_mismatch.primary/ACCESS.json')
    require(access['opened'] and not access['usable'] and not (root/'digest_mismatch.primary/formal').exists(),
            'post-open digest failure disposition differs')

    groups=read(cfg['groups']['path'])
    with h5py.File(root/'synthetic.h5','r') as h:
        raw={wid:(h[groups[wid]]['center_gt_trajs'][()],h[groups[wid]]['center_gt_trajs_mask'][()]) for wid in wids}
    oracle=root/'stage_a'
    stage.run_dual_scoring(cfg['formal']['path'],cfg['formal']['sha256'],cfg['certificate']['path'],cfg['certificate']['sha256'],
                           packing_receipt=cfg['packing']['path'],packing_receipt_sha256=cfg['packing']['sha256'],
                           access=stage.SyntheticLabels('oracle',raw),destination=oracle)
    checked=[]
    for role in ('formal','certificate'):
        for filename in ('ACTIONS.jsonl','WINDOWS.jsonl','RECEIPT.json'):
            key=role+'/'+filename
            require(file_sha(base/key)==file_sha(oracle/key),key+' differs from Stage A')
            checked.append(key)
        for suffix in ('.jsonl','_RECEIPT.json'):
            key=role.upper()+'_RADII'+suffix
            require(file_sha(base/key)==file_sha(oracle/key),key+' differs from Stage A')
            checked.append(key)
    require(all(read(base/(role+'_RADII_RECEIPT.json'))['status']=='passed' for role in ('FORMAL','CERTIFICATE')),
            'radius stage failed on baseline')

    import inspect
    # Independent oracle is built from original source by removing exactly the two raising conditions.
    code=ast.parse(inspect.getsource(stage.score_window))
    class WithoutResidualStop(ast.NodeTransformer):
        def visit_If(self,node):
            if len(node.body)==1 and isinstance(node.body[0],ast.Raise):
                msg=node.body[0].exc.args[0].value
                if msg in ('registered decomposition residual exceeds tolerance','registered T6 residual exceeds tolerance'):
                    return None
            return self.generic_visit(node)
    ns=dict(vars(stage))
    exec(compile(WithoutResidualStop().visit(code),'<registered arithmetic>','exec'),ns)
    meta=next(r for r in formal.windows if any(a['kind']=='R' for a in r['actions']))
    wid=meta['window_id']
    flagfields={'window_residual_exceeded','decomposition_residual_mm','decomposition_exceeded','T6_exceeded'}
    for fault,flag in [('T6','T6_exceeded'),('decomposition','decomposition_exceeded')]:
        out=score(fault,dict(deepcopy(cfg),fault=fault,fault_window=wid))
        got=[json.loads(line) for line in (out/'formal/ACTIONS.jsonl').read_text().splitlines()]
        rows=[r for r in got if r['window_id']==wid]
        gt=stage.read_label(raw,wid)
        want,best=ns['score_window'](meta,prediction_reader(formal,fault,wid)(meta),gt)
        require(any(r[flag] for r in rows) and all(r['window_residual_exceeded'] for r in rows),'missing residual flags')
        require(canonical([{k:v for k,v in r.items() if k not in flagfields} for r in rows])==canonical(want),
                'fault scores differ from unchanged arithmetic')
        outside=lambda rs:[r for r in rs if r['window_id']!=wid]
        baseline=[json.loads(s) for s in (oracle/'formal/ACTIONS.jsonl').read_text().splitlines()]
        require(canonical(outside(got))==canonical(outside(baseline)),'healthy window changed')
        local[fault]=dict(rows=len(rows),violations=sum(r[flag] for r in rows))
    for fault in ('nan','shape'):
        import shutil
        # A new private fixture root holds the modified H5; no change to the registered fixture bytes.
        variant=root.parent/(root.name+'_'+fault)
        variant.mkdir()
        for name in ['synthetic.h5','synthetic_registration.json','ACCESS_LOG.md']:
            shutil.copyfile(root/name, variant/name)
        req=deepcopy(cfg)
        req['run_root']=str(variant)
        req['log']=str(variant/'ACCESS_LOG.md')
        req['h5_path']=str(variant/'synthetic.h5')
        for purpose,old in cfg['unlocks'].items():
            body=read(old['path'])
            body['registration_path']=str(variant/'synthetic_registration.json')
            req['unlocks'][purpose]=new(variant/(purpose+'.unlock.json'),body)
        for key in ('F3','B10','RANK'):
            req['receipts'][key]=new(variant/(key+'.json'),read(cfg['receipts'][key]['path']))
        with h5py.File(req['h5_path'],'r+') as h:
            g=h[groups[wid]]
            if fault=='nan':
                g['center_gt_trajs'][0,0]=np.float32(np.nan)
            else:
                del g['center_gt_trajs']
                g.create_dataset('center_gt_trajs',data=np.zeros((29,4),dtype=np.float32))
        req['h5_sha256']=file_sha(req['h5_path'])
        invoke(variant,fault,'score',stamp_input(req,variant,fault))
        out=variant/(fault+'.primary')/'formal'
        invalid=read(out/'INVALID_WINDOWS.json')
        require([r['window_id'] for r in invalid]==[wid], 'wrong invalid support')
        for name in ('ACTIONS.jsonl','WINDOWS.jsonl'):
            actual=(out/name).read_bytes().splitlines()
            expected_rows=[line for line in (oracle/'formal'/name).read_bytes().splitlines() if json.loads(line)['window_id']!=wid]
            require(actual==expected_rows,'malformed truth changed a healthy row or scored a bad row')
    forbidden={'center_gt_trajs','center_gt_trajs_mask','history_xy','coordinates','trajectory','trajectories'}
    def inspect_keys(obj):
        if isinstance(obj,dict):
            require(not forbidden.intersection(obj),'coordinate field in results')
            for v in obj.values(): inspect_keys(v)
        elif isinstance(obj,list):
            for v in obj: inspect_keys(v)
    for p in base.rglob('*'):
        if p.suffix=='.json': inspect_keys(read(p))
        if p.suffix=='.jsonl':
            with p.open(encoding='utf-8') as f:
                for line in f: inspect_keys(json.loads(line))
    new(root/'PAIR_ACCEPTANCE.json',dict(status='pass',preopen_refusals=num,reference_files=checked,
                                        residuals=local,formal=expected,description=desc))
