# -*- coding: utf-8 -*-
import json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'facet_results.json').read_text(encoding='utf8'))
for row in rows:
 if row['facet'] not in sys.argv[1:]:continue
 print('\nQUERY',row['facet'],row['index'],row['source'])
 for v in row['results']: print(str(v['rank'])+'. '+v['title']+' | '+v['url'])
