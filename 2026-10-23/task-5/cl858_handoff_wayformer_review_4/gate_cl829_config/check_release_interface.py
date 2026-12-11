import hashlib,importlib,sys,difflib
from pathlib import Path
from unittest.mock import patch
T=Path(__file__).resolve().parents[2]
E=T/'cl829_mtr_formal_training_entry/exec'
old=(E/'run_gpu_v4_r2_config_118.py').read_text(encoding='utf-8')
new=(E/'run_gpu_v4_r2_config_118_r2.py').read_text(encoding='utf-8')
line="authorization = f'CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION {MANIFEST} {sha(Path(__file__).read_bytes())}'"
assert old.count(line)==1 and new==old.replace(line,line+" + ' [C06][C07]'")
sys.path.insert(0,str(E))
m=importlib.import_module('run_gpu_v4_r2_config_118_r2')
root=Path(__file__).parent/'authorization_fixture'
root.mkdir()
auth=f'CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION {m.MANIFEST} {m.sha(Path(m.__file__).read_bytes())} [C06][C07]'
for name,body,receipt_pass,expected in [('valid',auth,True,True),('wrong_marker','OTHER',True,False),('failed_receipt',auth,False,False)]:
    doc=root/(name+'.md');doc.write_text(body,encoding='utf-8')
    digest=m.sha(doc.read_bytes())
    (root/('CLAIMS_'+name+'.txt')).write_text('SYNTHETIC FIXTURE\ndraft sha256 after fill: '+digest+'\nRESULT: '+('PASS' if receipt_pass else 'REFUSE'),encoding='utf-8')
    calls=[]
    with patch.object(sys,'argv',['fixture','--after-ruling',str(doc),'--ruling-sha256',digest]),patch.object(m,'load_transport',lambda:calls.append('load')),patch.object(m,'run_once',lambda *a:{'fixture':True}):
        try: m.main();accepted=True
        except ValueError: accepted=False
    assert accepted==expected and bool(calls)==expected
    print('AUTH_INTERFACE',name,'expected',expected,'observed',accepted)
print('PASS exact_single_line_delta no_remote_calls')
