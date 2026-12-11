import hashlib,json,re,sys
from pathlib import Path
T=Path(__file__).resolve().parents[2]
E=T/'cl829_mtr_formal_training_entry/exec'
report=E/'DELIVERY_CL829_GPU_V4_R2_TARGET_CONFIG.md'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(report)=='a5206ca5b637c23830259633550a17516f96b4e054d51fdad6efa87c543ed240'
for doc in (report,E/'GPU_V4_R2_TARGET_CONFIG_ACCEPTANCE_CL829.md'):
    for path,digest in re.findall(r'^C\d+ \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$',doc.read_text(encoding='utf-8'),re.M):
        assert sha(T/path.replace('\\','/'))==digest,path
    print('DIRECT_BINDINGS PASS',doc.name)
checker=E/'check_gpu_v4_r2_target_config_local.py'
source=checker.read_text(encoding='utf-8')
out=Path(__file__).parent/'rehearsal'
old="RECORDS = HERE / 'records/gpu_v4_r2_config_rehearsal'"
assert source.count(old)==1
source=source.replace(old,'RECORDS = Path('+repr(str(out))+')')
old="'records/gpu_v4_r2_config_rehearsal/integration'"
assert source.count(old)==1
source=source.replace(old,repr((out/'integration').as_posix()))
sys.path.insert(0,str(E))
exec(compile(source,str(checker),'exec'),{'__file__':str(checker)})
print('REVIEW_PASS configuration_delta actual_entry_cutoff paths 15_integration_cases no_remote')
