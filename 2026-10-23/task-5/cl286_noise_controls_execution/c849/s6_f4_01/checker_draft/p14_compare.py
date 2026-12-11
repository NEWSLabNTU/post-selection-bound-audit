"""DRAFT exact raw/reduced comparisons and completed production-loop inventory."""
from pathlib import Path
import csv,hashlib,json,sys
import numpy as np
ROOT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT/'amendment04'))
import cl286_analysis as AN
from p14_common import approval,install_io_guard,load,digest,write_new
def report(path):return json.loads(Path(path).read_text(encoding='utf-8').split('\n```json\n')[1].rsplit('\n```',1)[0])
def main():
    approval();install_io_guard(ROOT);cfg=load(ROOT/'amendment04/config.json');binding=load(ROOT/'fixture_bindings.json');run=ROOT/'truth_run_01';case=cfg['p14']['case']
    assert case in ('F4a','F4b','F4c','F4d','F4e') and ROOT.name==case
    reference_root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01')
    assert Path(cfg['p14']['reference_fixture']).resolve()==reference_root
    def within(path,root):
        path=Path(path)
        if not path.resolve().is_relative_to(root.resolve()):raise ValueError('synthetic comparison path outside authorized root: '+str(path))
        return path
    compared=[]
    for role in ['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]:
        left=load(within(run/(role+'.result.json'),ROOT));right=load(within(reference_root/'truth_run_01'/(role+'.result.json'),reference_root))
        a=within(left['path'],ROOT).read_bytes();b=within(right['path'],reference_root).read_bytes()
        actual_hash=hashlib.sha256(a).hexdigest();reference_hash=hashlib.sha256(b).hexdigest()
        print('CL822_PAYLOAD '+json.dumps(dict(role=role,actual=actual_hash,expected=reference_hash,actual_bytes=len(a),expected_bytes=len(b))),flush=True)
        assert left['role']==right['role']==role and actual_hash==left['sha256'] and reference_hash==right['sha256'] and a==b
        compared.append(role)
    order=['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]
    receipts=[load(run/(role+'.actual.json')) for role in order]
    assert all(r['role']==role and r['status']=='completed' and r['opens']==r['closes']==1 for role,r in zip(order,receipts))
    assert all(r['gets']==r['unique_windows']==(cfg['replaceable'] if role.startswith('A') else cfg['windows']) for role,r in zip(order,receipts))
    assert [r['role'] for r in (json.loads(l) for l in (ROOT/'ROLE_SPAWNS.jsonl').read_text().splitlines())]==order
    assert len(list(run.glob('cross_*.completed.json')))==6
    assert load(run/'terminal.json')['status']=='completed'
    evidence=[];faults={('F4b','A2'):'post_access_capacity'}
    for i,seed in enumerate(AN.SEEDS,1):
        role='A'+str(i);receipt=receipts[i-1];reference=load(run/(role+'.result.json'));assert digest(within(reference['path'],ROOT))==reference['sha256']==receipt['resume_result_sha256']
        reduced=load(reference['path']);groups={(x['method'],x['index']):x['values'] for x in reduced['rows']}
        with within(binding['seeds'][seed]['windows'],ROOT).open(encoding='utf-8',newline='') as f:windows={w['window_id']:w for w in csv.DictReader(f)}
        ordered=sorted(windows,key=AN.utf8);positive=[w for w in ordered if int(windows[w]['L_w'])>0]
        assert len(windows)==cfg['windows'] and len(positive)==cfg['replaceable']
        assert set(groups)=={(m,j) for m in AN.METHODS for j in range(len(cfg['p14']['amplitudes'][m]))}
        raw=receipt['raw_gains'];fault=faults.get((case,role));resource_path=run/(role+'.raw_resources.json')
        if fault:assert not resource_path.exists()
        else:
            resources=load(resource_path);assert not resources['sampling_errors'] and resources['fault'] is None
        # Directory token is identical to the unchanged writer algorithm.
        from cl286_truth import document_bytes
        token=hashlib.sha256(document_bytes(dict(directory=str(run.resolve()),freeze=receipt['freeze_sha256'],binding=receipt['source_sha256']))).hexdigest()
        target=within(cfg['paths']['data'],ROOT)/'raw_gains'/token/(role+'.npz')
        assert not list(target.parent.glob('.'+role+'.npz.*.tmp'))
        if fault:
            assert raw['status']=='not_written' and not target.exists()
            assert raw['reason']=='insufficient capacity after role access'
            evidence.append(dict(role=role,fault=fault,status=raw['status'],reason=raw['reason'],no_residual=True,writer_entered=False))
        else:
            assert raw['status']=='written' and Path(raw['path'])==target and digest(target)==raw['sha256'] and target.stat().st_size==raw['bytes']
            assert resources['actual_stream_bytes']==raw['bytes']
            with np.load(target,allow_pickle=False) as z:
                ids=json.loads(z['window_ids_utf8'].tobytes());meta=json.loads(z['metadata_utf8'].tobytes());assert ids==positive
                assert (meta['role'],meta['seed'],meta['freeze_sha256'],meta['bindings_sha256'])==(role,seed,receipt['freeze_sha256'],receipt['source_sha256'])
                assert (meta['schema'],meta['metric'],meta['units'])==(1,'Top-1 ADE gain','mm')
                assert meta['window_order']=='positive-L_w windows in UTF-8 window_id order'
                assert meta['draw_order']=='score_draws score[1] in original ascending q order; values are not sorted'
                shares={(s['method'],s['amplitude_index']):s for s in meta['shares']};assert set(shares)==set(groups)
                expected_keys={'window_ids_utf8','metadata_utf8'};slices=0;p32=0
                for (method,index),values in groups.items():
                    item=shares[method,index];assert item['amplitude']==cfg['p14']['amplitudes'][method][index]
                    g=z[item['gains_key']];offset=z[item['offsets_key']];expected_keys.update((item['gains_key'],item['offsets_key']))
                    assert g.dtype==np.dtype('float64') and g.ndim==1 and np.isfinite(g).all()
                    assert offset.dtype==np.dtype('int64') and offset.shape==(len(positive)+1,) and offset[0]==0 and offset[-1]==len(g) and np.all(offset[1:]>=offset[:-1])
                    assert item['draws']==len(g);by_id={v['window_id']:v for v in values};assert list(by_id)==ordered
                    for j,wid in enumerate(positive):
                        w=windows[wid];L=int(w['L_w']);k=int(w['n_occ']);part=g[offset[j]:offset[j+1]];assert len(part)==k*L
                        expected=AN.reduce_draws(part,method,k,L)
                        assert all(by_id[wid][key]==value for key,value in expected.items()),(role,method,index,wid)
                        slices+=1;p32+=int(expected['P32'] is not None)
                    for wid in set(ordered)-set(positive):
                        assert all(by_id[wid][key]==value for key,value in AN.reduce_draws([],method,int(windows[wid]['n_occ']),0).items())
                assert set(z.files)==expected_keys
                if case=='N':assert p32>0
            evidence.append(dict(role=role,fault=None,status='written',sha256=raw['sha256'],bytes=raw['bytes'],positive_slices=slices,nonempty_P32_slices=p32,resources=resources))
        if case!='N':
            old=Path(cfg['p14']['reference_fixture'])/'truth_run_01';oldref=load(old/(role+'.result.json'));assert digest(within(oldref['path'],reference_root))==oldref['sha256']
            assert Path(reference['path']).read_bytes()==Path(oldref['path']).read_bytes(),'fault changed reduced scalar bytes'
    actual=report(run/'REPORT_CL286.md')
    if case!='N':
        prior=report(Path(cfg['p14']['reference_fixture'])/'truth_run_01/REPORT_CL286.md')
        assert set(actual)==set(prior)
        assert {k:v for k,v in actual.items() if k not in ('source_identities','accesses')}=={k:v for k,v in prior.items() if k not in ('source_identities','accesses')},'scientific report fields differ'
        count_keys=('role','seed','epsilon','opens','gets','closes','unique_windows','planned_windows','status')
        assert [{k:r.get(k) for k in count_keys} for r in actual['accesses']]==[{k:r.get(k) for k in count_keys} for r in prior['accesses']]
    print('P14_OBSERVED '+json.dumps(dict(role_counts=receipts,expected_roles=order,expected_opens_closes=1,expected_gets=dict(A=cfg['replaceable'],BC=cfg['windows']),expected_crosses=6)),flush=True)
    result=dict(passed=True,case=case,payload_comparisons=compared,roles=15,crosses=6,real_HDF5_opens=0,raw_checks=evidence,report_sha256=digest(run/'REPORT_CL286.md'),normalization='F4: compare all top-level science fields exactly; exclude only source_identities and access metadata; separately compare all declared access counts/status/role/seed. Reduced scalar payloads compare byte-for-byte to saved P2 normal fixture.',limits=['large partial temporary cleanup not measured','real OOM process termination not simulated'])
    write_new(ROOT/'P14_COMPARISON.json',result);print('P14_COMPARISON '+json.dumps(result),flush=True)
if __name__=='__main__':main()
