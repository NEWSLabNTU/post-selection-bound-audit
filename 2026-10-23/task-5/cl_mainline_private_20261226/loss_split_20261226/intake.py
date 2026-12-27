from pathlib import Path
from hashlib import sha256
import sys
print(sys.version)
def sha(p):return sha256(p.read_bytes()).hexdigest()
for f,exp in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_LOSS_SPLIT_AND_CLAIM_20261226.md","3df88f4a3159a9d0ee4bf9341db754ca3e0f3342c47a67fd59d9fdbb6e387a64"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_OWN_MENU_INFORMATION.md","9d97d5f397963bb241e8735e0e227ce85bc4579557a65b57c58d0b845e32c2f4"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"],["cl_mainline_private_20261226/what_transfers_20261226/WHAT_TRANSFERS_REVIEW_20261226_r2.md","4a90388971ca79582f557f249f0b3edf66a22bb19defa8b5c4e27bbb86ffbb1e"],["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"]]:
 p=Path(f)
 matches=[]
 for q in sorted(p.parent.glob('CLAIMS_'+p.stem+'*.txt')):
  tail=q.stem[len('CLAIMS_'+p.stem):]
  if tail and not tail.strip('_').isdigit():continue
  r=q.read_text(encoding='utf-8-sig').splitlines()
  y=next((line.partition(': ')[2] for line in r if 'draft sha256 after fill:' in line),'')
  print('RECEIPT',q.name,y,r[-1])
  if y==exp and r[-1]=='RESULT: PASS':matches.append(q)
 print('Matched pass receipt for supplied digest observed',len(matches),'expected one',exp)
 if len(matches)!=1:raise SystemExit(2)
 print('ACCEPTED',matches[0].as_posix(),sha(matches[0]))
 h=sha(p)
 print(f,'observed',h,'expected',exp)
 if h!=exp:raise SystemExit(2)
for k in ('research-core','research-analysis'):
 p=Path('C:/Users/12254/.codex/skills')/k/'SKILL.md'
 print(k,sha(p))
