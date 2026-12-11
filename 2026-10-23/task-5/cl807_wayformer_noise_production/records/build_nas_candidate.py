"""Derive NAS candidate from the delivered MTR candidate without numerical changes."""
from hashlib import sha256
import difflib
from pathlib import Path

task=Path(__file__).resolve().parents[1]
source=task/'code/run_cl807_production_mtr_r2.py'
raw=source.read_bytes()
if sha256(raw).hexdigest()!='490dac7602460a5f9175df1c69b3d56fc6ea1d21917de1538778597d28843d13':raise ValueError('delivered candidate differs')
text=raw.decode()
text=text.replace("'plan','admission-probe','parent'","'plan','parent'")
text=text.replace("    parent_baseline=control.capture(protected) if args.op in ('plan','parent') else None\n    if args.op=='admission-probe':\n        print('CL807_MTR_ADMISSION_PROBE',json.dumps(control.admission_probe(protected),sort_keys=True),flush=True)\n        return\n",
    "    parent_baseline=control.capture(protected) if args.op=='parent' else None\n"
    "    nas_spec=doc['nas_input']\n"
    "    nas_path=Path(__file__).with_name('cl807_nas_input_r1.py')\n"
    "    if sha256(nas_path.read_bytes()).hexdigest()!=nas_spec['module_sha256']:raise ValueError('NAS input module SHA differs')\n"
    "    import cl807_nas_input_r1 as nas\n"
    "    nas_binding,nas_receipt=nas.load_binding(nas_spec)\n")
text=text.replace('    class Production(base.Run):\n',
    '    class Production(base.Run):\n'
    '        def __init__(self,args):\n'
    '            nas.initialize(self,args,base,nas_binding,nas_receipt)\n\n'
    '        def window(self,wid):\n'
    '            return nas.window(self,wid,base)\n\n')
text=text.replace("    # Gate receipts remain", "    run.control_identity.update(nas_input_binding_sha256=nas_spec['binding_sha256'],\n"
    "        nas_input_module_sha256=nas_spec['module_sha256'],history_cache_path=str(run.cache_path))\n"
    "    # Gate receipts remain")
text=text.replace("execution=False,protected_training=parent_baseline)",
    "execution=False,protected_training_admission='NOT_RETRIED',history_cache_path=str(run.cache_path),"
    "index_path=str(run.cache_path/'INDEX.json'),index_sha256=run.cache_sha,nas_reads=nas.plan_reads(run))")
if 'admission-probe' in text or text==raw.decode():raise ValueError('candidate derivation incomplete')
target=task/'code/run_cl807_production_nas_r3.py'
with target.open('w',encoding='utf-8',newline='\n') as f:f.write(text)
with (task/'records/PRODUCTION_MTR_R2_TO_NAS_R3.diff').open('w',encoding='utf-8',newline='\n') as f:
    f.write(''.join(difflib.unified_diff(raw.decode().splitlines(True),text.splitlines(True),fromfile=source.name,tofile=target.name)))
print('CL807_NAS_CANDIDATE',sha256(target.read_bytes()).hexdigest())
print('CL807_NAS_INPUT_MODULE',sha256((task/'code/cl807_nas_input_r1.py').read_bytes()).hexdigest())
