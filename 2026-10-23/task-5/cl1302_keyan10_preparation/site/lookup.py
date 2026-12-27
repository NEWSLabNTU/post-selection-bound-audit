"""Locate administrative interfaces among the files of known service deliveries only."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
rows=[('reference','directory','direct program count','candidate program names and SHA-256','category')]
for k in 'A00 A04 A19 A20 B00 B17 B18 B34 H04 B13 A56'.split():
    p=identify(k).parent
    files=[q for q in p.iterdir() if q.suffix in ('.py','.sh','.sql') and q.is_file()]
    candidates=[q for q in files if re.search('site|service|boot|witness|counter|custod|trusted|signer|authority|iso|auth|archive|issuer|supervis|audit|outer|q6',q.name,re.I)]
    rows.append((k,str(p),len(files),' / '.join(q.name+' '+sha(q) for q in sorted(candidates)) or '-','PC deliveries only, no host or private directory inspection'))
table('site/LOOKUP.tsv',rows)
print(len(rows)-1,sum(r[2] for r in rows[1:]))
