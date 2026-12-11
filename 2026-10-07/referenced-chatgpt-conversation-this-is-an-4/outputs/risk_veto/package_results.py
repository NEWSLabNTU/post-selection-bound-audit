from common import *
import zipfile
def main():
    assert read(RESULT/'final_audit.json')['passed'];path=ROOT/'risk_veto_results_full.zip';manifest={};count=0
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,6) as z:
        def add(q,name):
            nonlocal count
            data=q.read_bytes();z.writestr(name,data);manifest[name]=hashlib.sha256(data).hexdigest();count+=1
        for q in ROOT.rglob('*'):
            if not q.is_file() or q==path or q.name=='DELIVERY_MANIFEST.json' or '__pycache__' in q.parts or q.name.endswith('.partial'):continue
            rel=q.relative_to(ROOT)
            if rel.parts[0] in ['assets','existing_motion','vendor'] or (len(rel.parts)>1 and rel.parts[:2]==('results','deep_features')):continue
            if q.suffix=='.zip' and q.name!='assets.zip':continue
            add(q,'selector_risk_veto_v1/'+rel.as_posix())
        # Self-contained frozen B controls + compact184 inputs; no nuPlan rawDB needed.
        for n in ['plan.json','execution.json','engine.py','shared_ranker.py','worker.py','hydrate.py','compact_inputs.zip']:
            add(BASE/n,'selector_listwise_v1/'+n)
        for q in (BASE/'results/refit/B').rglob('*'):
            if q.is_file():add(q,'selector_listwise_v1/'+q.relative_to(BASE).as_posix())
        add(BASE/'results/tables/per_scene.csv','selector_listwise_v1/results/tables/per_scene.csv')
        z.writestr('BUNDLE_SHA256_MANIFEST.json',json.dumps(manifest,indent=2))
    write(ROOT/'DELIVERY_MANIFEST.json',dict(file=path.name,bytes=path.stat().st_size,sha256=sha(path),files=count,self_contained=True,CPU=True,GPU=False,regenerate_deep_features_from_saved_donors=True))
    print('ARCHIVE_READY',path.stat().st_size,flush=True)
if __name__=='__main__':main()
