from pathlib import Path
from hashlib import sha256
import sys
print(sys.version)
def sha(p):return sha256(p.read_bytes()).hexdigest()
for f,exp in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_OWN_MENU_AND_FALLBACK_20261226.md","c2aa2c259f5738cb92cc342b9a17ddd195eb758730b93e42443c9ec32f4be81f"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r2_ADD_SWAP_WITH_WEIGHT.md","8c8d744fc0e59f1bb6d6cfa644ed0bf8aef648012b5bac7f277ea06035965489"],["cl_mainline_private_20261226/loss_split_20261226/LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md","7d7a5c3867867261b89b7425b67ddc3a010306f91015cb4f95cc930ec48f3d0e"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"],["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"]]:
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
