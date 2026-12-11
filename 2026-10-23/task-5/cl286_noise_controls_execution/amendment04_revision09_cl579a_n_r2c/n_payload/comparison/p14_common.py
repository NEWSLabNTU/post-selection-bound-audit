"""Comparison resumes existing work; all r1 gates except new-work time window."""
from pathlib import Path
import importlib.util,json,os
def approval(starting=False):
    root=Path(os.environ['CL286_P14_BUNDLE'])
    spec=importlib.util.spec_from_file_location('cl578_bundle_common',root/'p14_common.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    result=m.approval(starting=False)
    run=root/'cases/N/truth_run_01';launch=json.loads((run/'launches/0002.json').read_bytes());terminal=json.loads((run/'terminal.json').read_bytes())
    if launch['generation']!=2 or terminal['generation']!=2 or terminal['status']!='completed':raise RuntimeError('comparison requires completed generation 2')
    return result
