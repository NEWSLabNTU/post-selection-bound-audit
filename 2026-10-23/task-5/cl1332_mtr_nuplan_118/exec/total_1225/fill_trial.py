import json
from pathlib import Path
H = Path(__file__).parent
f = dict(_radii_line=191, _refusals=36, _full_count='60/60', _disk='267G', _disk_n=1, _rank_line="doc['status'] == 'pass' if gate == 'RANK' else settled(", _ties_regex='^MAP_TIES .*"status": "pass"', _files_ok_n=1,
         _cor_line='报 07 的事后赢家里切换动作占多少', _claims_report=[])
(H / 'FILL.json').write_text(json.dumps(f, ensure_ascii=False, indent=1), encoding='utf-8')
