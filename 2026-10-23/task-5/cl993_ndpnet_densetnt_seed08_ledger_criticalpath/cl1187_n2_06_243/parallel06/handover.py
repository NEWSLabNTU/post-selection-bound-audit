from pathlib import Path
import hashlib,sys
p=Path(__file__).resolve().parent;root=p.parents[2];l=root/'cl131_post_seed2_tools/phase_b/ssh_log'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def rel(f):return 'T5\\'+str(f.relative_to(root))
def record(n):return l/(str(n)+'_10.4.42.243')/'stdout.txt'
def output(stem,text,files,claims):
 out=p/(stem+'.md')
 with out.open('x',newline='\n') as f:
  print(text,file=f)
  print('```claims',file=f)
  for i,x in enumerate(files,1):print(f'C{i:02d} | sha | {rel(x)} | {sha(x)}',file=f)
  print('N01 | nocode | Owner scope, operational decisions and limitations',file=f)
  for i,(x,pat,n) in enumerate(claims,60):print(f'C{i} | output | {rel(x)} | regex {pat} | exactly {n}',file=f)
  print('```',file=f)
 print(sha(out))
if __name__=='__main__':
 files=[p/n for n in ['arm.sh','stage.sh','takeover.sh','guard.py','parallel_runner.py','build.py','pre.tsv']]+[record(n) for n in [9378,9379,9380,9381,9384]]+[p.parent/'code/config_N2_06.json',p.parent/'code/switch_n2_06.sh',p.parents[1]/'cl1180_n1zero243/code/runner.py',p.parents[1]/'cl1180_n1zero243/code/check_zero.py',root/'cl1265_ndpnet06_243_zero_parallel/OWNER_CL1265.txt',root/'cl1249_ndpnet08_host_placement/RECORD_CL1249A_OWNER_AND_243_ZERO.md']
 output('PLAN_243_PARALLEL06',"""# CL1265 | NDPNet 06 on 243
Tier 1 - Concurrent owners could duplicate a shard. Preserve evidence and allow only one N2 writer.
Action: none

The owner permits replacing the sleeping WAIT_N1 switch only. No change to N1, another computation, the other seeds, or positive amplitude [C17][N01]. The existing switch waits for N1 and would request the card via YIELD. Its original bytes remain intact [C14]. PID 2855142 was observed with only a sleeping child. The N1 runner is PID 2288322. Completed 32 of 48 N1 shards, with the next shard advancing from three to four windows [C08][C09][C10][C11][C12].

The 68 manifest entries matched on 243, three scheduler files pending placement and target verification [C07][C11][C60]. Stage first, then arm once by digest after coordination [C01][C02][N01]. The original N2 lock covers the handover and two windows. The sole runner reacquires it for the shards. Recheck the old switch and its sleeping child by identity, signal only the switch through a PID descriptor and confirm exit before starting [C03][C04][C05]. If a failure follows retirement, report the uncovered wait rather than starting another copy [N01].

The parallel scheduler recognizes only the verified N1 child, keeps the original one-process N2 order and requires 16000 MiB free before each N2 shard. The extra 8000 MiB reserves room for N1. The original entry, config, shards, keys, checks, batch placement and output area remain unchanged [C03][C05][C06][C13][C15][C16]. Screen numerical differences separately from the start threshold. Stop scientific interpretation on any registered mismatch. An arithmetic zero does not certify byte identity [C16][C18][N01].""",files,[(p/'pre.tsv','MATCH',68)])
