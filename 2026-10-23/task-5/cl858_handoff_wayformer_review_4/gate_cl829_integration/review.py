import hashlib, json, runpy, sys
from pathlib import Path
from unittest.mock import patch
T=Path(__file__).resolve().parents[2]
E=T/'cl829_mtr_formal_training_entry/exec'
B=E/'prepared_gpu_boundary_v4_r2'
sys.path.insert(0,str(E))
checker=E/'check_gpu_v4_r2_integration_local.py'
assert hashlib.sha256(checker.read_bytes()).hexdigest()=='94e63d795ce0da5216dfc1f07e8274f4137e312fc7fb3b706044f8df2ac84436'
source=checker.read_text(encoding='utf-8')
old="RECORDS = HERE / 'records/gpu_v4_r2_integration_rehearsal'"
assert source.count(old)==1
source=source.replace(old,"RECORDS = Path("+repr(str(Path(__file__).parent/'rehearsal'))+")")
exec(compile(source,str(checker),'exec'),{'__file__':str(checker),'__name__':'review_fixture'})
sys.path.insert(0,str(E/'entry_r2'))
import entry_config
config=json.loads((B/'config.json').read_bytes())
assert hashlib.sha256(Path(entry_config.__file__).read_bytes()).hexdigest()==config['fields']['entry_code_sha256']['value']['entry_config.py']
config.pop('mtr')
try:
    entry_config.resolve(config,'segment')
except entry_config.ConfigRefused as exc:
    print('ACTUAL_CONFIG_REFUSAL',str(exc))
    assert 'outside write_domain' in str(exc)
else:
    raise AssertionError('Expected actual configuration rejection')
print('REVIEW_DONE 15_fixture_cases_pass actual_config_refuses no_remote_execution')
