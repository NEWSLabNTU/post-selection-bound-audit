"""AM 28H. Admin name delta in selected known locations, no recursion or original run material."""
from pathlib import Path
import sys,re
from hashlib import sha256
from datetime import datetime

base=Path(__file__).resolve().parent
T=base.parents[3]
M=base.parent
def check(label,actual,want):
    print(label,'observed=',actual,'expected=',want,flush=True)
    if actual!=want:raise SystemExit(1)
def dig(p):return sha256(p.read_bytes()).hexdigest()

print(datetime.now().astimezone().isoformat())
check("self before",dig(Path(__file__)),sys.argv[1])
for path,h in [
  [
    "cl1329_keyan11\\range_a04_28d_distance\\history_d1.py",
    "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
  ],
  [
    "cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py",
    "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
  ],
  [
    "cl1329_keyan11\\range_a04_28e\\counts_e.py",
    "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
  ],
  [
    "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_am2_pc28\\records\\premises_w21.tsv",
    "5d233fd309991bfbf23aee6681490d71a9f8f067edd2370d0c7552e3ac188841"
  ]
]:
    check(path,dig(T/path),h)
am=M/'aux_pc28/records/am_premises28.tsv'
am2=M/'aux_am2_pc28/records/premises_w21.tsv'
prior={r.split('\t')[-1].replace(chr(92),'/') for p in (am,am2)
       for r in p.read_text('utf-8-sig').splitlines() if '\t' in r}
print('administrative map',am.relative_to(T),dig(am))
for r in (M/'aux_am2_pc28/W21_AM2_28.tsv').read_text('utf-8-sig').splitlines():
    parts=r.split('\t')
    if parts[0] in ('10','11','12','13','14','15'):
        print('AM2',*parts[:3],parts[-1])
for path in (M.parent/'cl1314_mt',M,M/'response_table',M/'first_read_fields',M/'first_read_final',
             M/'first_read_two_kept',M/'order139s07',M/'order139s08',M/'tail08',M/'terminal08',M/'link08prod'):
    print('admin delta only, name scope',path.relative_to(T))
    for pattern in ('*.md','RECEIPT*.txt','ACCEPT*.txt','HANDOFF*.txt'):
        for p in sorted(path.glob(pattern)):
            if not re.match('^(?:ACCEPT|RECEIPT|ACK|HANDOFF|DELIVERY|RULING|SIGNED|REPORT|验收|签收)',p.name,re.I):continue
            if re.search('stop|refus|reject|sealed|hold|private|raw|speed|draft|failed|halt|拒|停|封存|受限|标签',p.name,re.I):continue
            key=p.relative_to(T).as_posix()
            if key not in prior:print('non-prior name only',key)
check('self after',dig(Path(__file__)),sys.argv[1])
