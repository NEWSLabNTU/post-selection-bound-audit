"""Add a control-only watch binding to the previously delivered production entry."""
import ast,json
from hashlib import sha256
from pathlib import Path

task=Path(__file__).resolve().parents[1]
source=task/'code/run_cl807_production_candidate.py'
raw=source.read_bytes()
if sha256(raw).hexdigest()!='eb379df5989d6f95401852b07887527ab343db79d472d8422915f6c287bda6f2':raise ValueError('delivered candidate changed')
text=raw.decode()
text=text.replace("('template-check','plan','parent','share','manifest')","('template-check','plan','admission-probe','parent','share','manifest')")
text=text.replace("    # Import the already-verified numerical bundle only on the target host.",'''    control_path=Path(__file__).with_name('cl807_mtr_control_r1.py')
    control_spec=doc['training_control']
    if sha256(control_path.read_bytes()).hexdigest()!=control_spec['module_sha256']:raise ValueError('training control module SHA differs')
    import cl807_mtr_control_r1 as control
    protected=control.load_control(control_spec)
    parent_baseline=control.capture(protected) if args.op in ('plan','parent') else None
    if args.op=='admission-probe':
        print('CL807_MTR_ADMISSION_PROBE',json.dumps(control.admission_probe(protected),sort_keys=True),flush=True)
        return
    # Import the already-verified numerical bundle only on the target host.''')
text=text.replace("    class Production(base.Run):","""    class Production(base.Run):
        def gpu_context(self,purpose):
            return control.gpu_context(self,purpose)
""")
text=text.replace("    run.root=target","""    run.root=target
    run.training_control=protected
    run.control_identity.update(production_control_sha256=control_spec['module_sha256'],
        protected_training_binding_sha256=control_spec['binding_sha256'])""")
text=text.replace("destination=str(target),execution=False)","destination=str(target),execution=False,protected_training=parent_baseline)")
text=text.replace("        command=[sys.executable,", """        baseline_path=target/'records/MTR_BASELINE.json'
        if baseline_path.exists():
            fixed=json_read(baseline_path)
            control.validate_sample(protected,fixed)
        else:json_new(baseline_path,parent_baseline)
        command=[sys.executable,""")
target=task/'code/run_cl807_production_mtr_r2.py'
ast.parse(text)
with target.open('x',encoding='utf-8',newline='\n') as f:f.write(text)
probe=task/'records/CL807_MTR_BASELINE_PROBE_RAW.txt'
doc=json.loads(next(r.split(' ',1)[1] for r in probe.read_text(encoding='utf-8-sig').splitlines() if r.startswith('CL807_MTR_BASELINE_PROBE ')))
doc['schema']='cl807-mtr-training-watch-v1'
doc['gpu_uuid']='GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
doc['baseline_policy']='Capture fresh registered 60-step baseline before parent source imports; keep fixed across its shares and resumes. Hold CL807 only on protected identity change, stale timing or original 1.10 comparison.'
binding=task/'MTR_WATCH_BINDING_S06_r2.json'
with binding.open('x',encoding='utf-8') as f:json.dump(doc,f,sort_keys=True,indent=2);f.write('\n')
for p in (target,task/'code/cl807_mtr_control_r1.py',binding):print(p.name,sha256(p.read_bytes()).hexdigest())
