"""Before first report execution: exclude still-open runner streams from the artifact manifest.
The v1 report generator has never been run. Its manifest would otherwise hash its
own stdout before the final print. Preserve v1 and create v2; no check predicate,
failure evidence, source data, tolerance, or tool-call scan scope is changed.
"""
from pathlib import Path
import hashlib,json
C=Path(__file__).resolve().parent
old=C/'delivery_stop_report.py';new=C/'delivery_stop_report_v2.py'
source=old.read_text(encoding='utf-8')
before="manifest={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file()}"
after="manifest={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file() and not p.name.startswith('stop_report.')}"
if source.count(before)!=1:raise ValueError('Expected manifest source line must occur once')
updated=source.replace(before,after).replace('为 `delivery_stop_report.py`','为 `delivery_stop_report_v2.py`')
with new.open('x',encoding='utf-8',newline='\n') as f:f.write(updated)
record=dict(reason=__doc__,old_path=str(old),old_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),new_path=str(new),new_sha256=hashlib.sha256(new.read_bytes()).hexdigest(),v1_executed=False,check_predicates_changed=False)
with (C/'records/STOP_REPORT_V2_REASON.json').open('x',encoding='utf-8') as f:json.dump(record,f,indent=2)
print(json.dumps(record))
