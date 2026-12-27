from plan import *
import json
status=r/'cl1255_status01';stage=r/'cl1255_stage01';start=r/'cl1255_start01'
lines=status.read_bytes().splitlines(keepends=True)
assert hashlib.sha256(b''.join(lines[9:-3])).hexdigest()==lines[8].decode().split()[0]
rows=[json.loads(l[7:]) for l in lines if l.startswith(b'RESULT ')]
keys=json.loads((p/'selected.json').read_text())
assert [(i,k.split(':')[0]) for i,(w,k,t) in enumerate(keys)]==[(a['index'],a['group']) for a in rows]
for f in [stage,start]:
 assert f.read_text().count(': OK\n')==6 and 'EXIT 0' in f.read_text()
assert 'MATCH 26315' in start.read_text()
with (p/'active.tsv').open('x',newline='\n') as out:
 for l in (p/'site.tsv').read_text().splitlines():
  a=l.split('\t')
  if a[0]=='host':print(l,'activation_sha256','activation_receipt','operator',sep='\t',file=out)
  else:
   if a[6]=='PENDING':
    assert Path(a[4]).name+': OK' in stage.read_text() and sha(Path(a[2]))==a[3]
    a[6]='MATCH';a[7]=str(stage)
   print(*a,a[3],start,'NDPNet DenseTNT executor',sep='\t',file=out)
files=[p/'PLAN_CL1255A_133_r2.md',p/'CLAIMS_PLAN_CL1255A_133_r2.txt',stage,start,status,p/'active.tsv',p/'replay.py',p/'selected.json',p/'prior.json',p/'original.sha256',p/'job.sha256',p/'status.sh',p/'finish.py',p/'CLAIMS_PLAN_CL1255A_133.txt',q/'SUPPLEMENT_CL1255A_OWNER_r2.md']
write('REPORT_CL1255A_133',"""# DenseTNT 08 | CL1255A original host diagnosis on 133
Tier 1 - The selected keys cannot establish whole-ledger or cross-host identity. Preserve the records.
Action: read-only

## Result

All 47 selected actions from 34 windows matched the original 133 rows. All six native modes in order matched by little-endian float64 bytes for the first 30 frames, all six raw scores matched by bytes and the first-choice indices matched by integer value. Maximum absolute coordinate difference was 0 m and maximum absolute score difference was 0 [C01][C05][C07][C08][C60][C61][C62][C63].

| Group | Replayed | Exact combined | Evidence |
|---|---|---|---|
| D global coordinate maximum | 1 | 1 | [C05][C61] |
| R mean first-choice distance above 1 m | 18 | 18 | [C05][C62] |
| S0 original over-list | 28 | 28 | [C05][C63] |

No previously covered keys identified, none substituted or repeated. The first two were the global coordinate maximum and the largest R first-choice mean. There were no omitted candidates or missing manifest items [C01][C05][C08][C09][C13][C64][C65][C66]. The priority sample and original ledger are specific to this host. No claim for other rows, later frames, other machines or a noise baseline [C15][N01].

## Execution

The first PC plan lacked two claim tags. Its refusal is retained. The corrected plan passed before staging [C01][C02][C14]. On 133, all 26315 original pins and six newly placed files matched prior to activation. Total 26321 matches, zero missing, conflicts or unchecked items within this manifest. Verification times and GPU UUID are bound in the receipts [C03][C04][C06][C10][C11][C65][C67]. The original environment was used in place. Only the diagnostic directory received new server files [C01][C03][C04][C07][N01].

One tmux job ran from 12:13:27 to 12:13:31 on 2026-12-15 at UTC+08. Wall time was about four seconds at log resolution. The activation check began at 12:12:01. The job ended with exit code 0. The terminal record includes the server log digest and the individual comparison results. The local report builder verified the captured log against that digest [C04][C05][C12][C13][C68].""",files,[(status,'^COMPLETE 47$',1),*[(status,'^RESULT .*"group": "' + key + '", "xy_equal": true, "scores_equal": true, "top_equal": true, "max_xy": 0[.]0, "max_score": 0[.]0,',n) for key,n in [('D',1),('R',18),('S0',28)]],(status,'^BEGIN ',47),(p/'active.tsv','MATCH',26321),(status,'^BEGIN 1 R$',1),(start,'^MATCH 26315$',1),(status,'^END rc=0 ',1)])
