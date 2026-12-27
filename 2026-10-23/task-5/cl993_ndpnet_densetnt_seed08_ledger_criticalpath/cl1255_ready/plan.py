from pathlib import Path
import hashlib
p=Path(__file__).resolve().parent;d=p.parent;root=d.parent;r=d/'n0_entry/records';q=root/'cl1255_dense08_133_reproduction';e=d/'dense08_ledger'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def rel(f):return 'T5\\'+str(f.relative_to(root))
def write(stem,body,files,more):
 out=p/(stem+'.md')
 with out.open('x',encoding='utf8',newline='\n') as f:
  print(body,file=f)
  print('```claims',file=f)
  for i,x in enumerate(files,1):print(f'C{i:02d} | sha | {rel(x)} | {sha(x)}',file=f)
  print('N01 | nocode | Scope, review of prior evidence, decisions and estimated duration',file=f)
  for i,(x,regex,n) in enumerate(more,60):print(f'C{i} | output | {rel(x)} | regex {regex} | exactly {n}',file=f)
  print('```',file=f)
 print(sha(out))
if __name__=='__main__':
 files=[q/'DISPATCH_CL1255_DENSE08_133_READINESS_r2.md',q/'SUPPLEMENT_CL1255A_OWNER_r2.md',q/'OWNER_CL1255.txt',r/'cl1255_meta01',r/'cl1255_env01',r/'dense08_final_133_01.txt',e/'scripts_r2/run_ledger_08_root.sh',e/'entry_s08/run_ledger_133.sh',e/'entry_s08/predict_ledger_133.py',d/'receipts_cl1091/receipts/receipt_20261008.json',d/'receipts_cl1091/outputs/CHECK_INPUT_ROOT_01.txt',d/'DELIVERY_DENSE08_LEDGER_FINAL_20261213.md',d/'DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md',r/'cl1093_sources133_01.txt',d/'dense_after06/outputs/result_08.json',d/'dense_after06/code/compare_main_133.py',r/'cl1255_over01',r/'cl1255_pre01']
 files+=[p/n for n in 'select55.py selected.json prior.json pins.py original.sha256 site.tsv make55.py replay.py run.sh job.sha256 stage.sh start.sh bind55.py pre.sh metadata.sh env55.sh list118.sh origin.tsv'.split()]
 files+=[d/'n0_entry/tools/n0_133.py',root/'cl1220_multiobj_readiness_and_deployment/DEPLOYMENT_RULE_CL1220.md',d/'cl1201_ready/base133.tsv',e/'scripts_r2/launch08_02.sh',q/'CLAIMS_SUPPLEMENT_CL1255A_OWNER_r2.txt',q/'CLAIMS_DISPATCH_CL1255_DENSE08_133_READINESS_r2.txt']
 write('PLAN_CL1255A_133',"""# CL1255A | Original DenseTNT 08 host diagnostic
Tier 1 - A wrong identity would invalidate the diagnosis. Retain evidence and stop on uncertainty.
Action: none

## Scope and prior evidence

Only the supplemented diagnostic is authorized [C01][C02][C03][C41][C42]. The original 133 launch used the p5plus entry and native inputs, with the root partition wrapper, checkpoint, scratch and ledger. The retained entry shell was checked at launch but points to other output and checkpoint locations. Never execute it for this replay [C04][C05][C06][C07][C08][C10][C11][C40]. At the observed snapshot GPU0 had 32088 MiB free, p5plus 88381165568 bytes free and root 19327610880 bytes free [C04]. Use the exclusive p5plus directory for all new outputs and caches [C27][C29].

No matching prior repeat was located for the 47 candidate keys. Existing original readback and comparisons of stored rows do not establish an independent same-machine forward [C12][C13][C15][C21][N01]. Before each key require the same uncovered record and an exclusive start marker. If new coverage appears stop before that key and exclude it from further execution. No automatic retry [C26][N01].

The pinned existing over-list has 11416 distinct keys. Keep its 28 S0 members regardless of printed coordinate rounding. Exactly 18 R rows exceed a first-choice mean distance of 1 m, with no printed boundary tie. Use the single global coordinate maximum D first, the single highest R mean second, then S0 by coordinate and remaining R by mean, descending with original file order for ties. There are 47 distinct keys in 34 windows [C15][C16][C17][C19][C20][C35][C62]. No substitute or new comparison across hosts [N01].

## Activation conditions

The original manifest covers 26315 dependencies. All matched on 133 before staging, with zero missing or unresolved in this inventory. Six new files remain pending target verification [C04][C05][C10][C14][C18][C22][C23][C24][C28][C32][C33][C34][C36][C38][C39][C60][C61]. Runtime pins describe the installed environment and the recorded NumPy overlay. They cannot reconstruct a historical process memory image [C05][C06][N01].

The candidate retains the production single-item call, ordered physical input checks, seed, evaluation mode, dtype, score argmax and inference order within each forward [C09][C25][C26][C27]. It uses selected actions only, in priority order. First require the checkpoint, argument and run identity, verified input bytes, metadata, exact key, consumed IDs and reference first choice. Compare all six ordered native modes through frame 30 and six raw scores by little-endian float64 bytes, first choice by integer value. Report separate maxima and stop on the first difference or failed check. No conclusions about unexamined actions or reference replacement [C02][C26][N01].

After the plan gate and coordinator readiness notice, from the project root run the following commands once, in order. Check the six staged hashes and exit receipt before the second command. The second rechecks the original manifest, UUID and capacity before one tmux session. A literal escape in the GPU variable expansion was removed during PC preparation before use [C29][C30][C31][C37][N01].

```powershell
python -B cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/tools/n0_133.py run cl1255_stage01 cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1255_ready/stage.sh
python -B cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/tools/n0_133.py run cl1255_start01 cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1255_ready/start.sh
```

Allow about two to five minutes including the verification pass based on the prior hash duration. No production, labels, additional fitting, change of baseline, or cleanup [C02][C18][N01].""",files,[(r/'cl1255_pre01','^MATCH 26315$',1),(p/'site.tsv','MATCH',26315),(r/'cl1255_over01','^[^,]+,S0,',28)])
