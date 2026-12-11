"""Ship all150 checkpoint states, curves, scores and hashes; no raw nuPlan needed."""
from bootstrap import *
import zipfile,hashlib
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);assert read(root/'audit/final_protocol_audit.json')['passed']
    assert read(root/'audit/figure_data_audit.json')['passed']
    path=HERE.parent/'cross_backbone_training_budget_results_v1.zip';checks={}
    files=[]
    for p in HERE.rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts and p.name!='DELIVERY_MANIFEST.json' and not p.name.endswith('.partial'):
            files.append((p,'training_budget_ablation/'+str(p.relative_to(HERE)).replace('\\','/')))
    for p in (HERE.parent/'cross_backbone_validation/cross_backbone').glob('*.py'):
        files.append((p,'cross_backbone_validation/cross_backbone/'+p.name))
    for name in ('local_support.py','losses.py'):
        files.append((HERE.parent/'objective_ablation'/name,'objective_ablation/'+name))
    files.append((HERE.parent/'cross_backbone_validation/config.server.json','cross_backbone_validation/config.server.json'))
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p,name in files:
            data=p.read_bytes();checks[name]=hashlib.sha256(data).hexdigest();z.writestr(name,data)
        z.writestr('SHA256_MANIFEST.json',__import__('json').dumps(checks,indent=2))
    with zipfile.ZipFile(path) as z:
        for name,h in checks.items():assert hashlib.sha256(z.read(name)).hexdigest()==h
    write(HERE/'DELIVERY_MANIFEST.json',dict(completed=True,trajectories=30,checkpoints=150,CPU_only=True,
        fixed1000_terminal=True,OOF_selection=False,baseline100_weights_and3000_scores_exact=True,
        frozen_input_archive_already_delivered='objective_ablation_frozen_inputs_v1.zip',
        figure_data_checked=True,browser_visual_QA=False,archive=path.name,bytes=path.stat().st_size,
        sha256=sha(path),files=len(checks)))
    print('COMPLETE_TRAINING_BUDGET_ARCHIVE',path.name,path.stat().st_size)
if __name__=='__main__':main()
