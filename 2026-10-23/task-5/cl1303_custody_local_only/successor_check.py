"""Administrative proofs only. No journal access in this checker."""
from pathlib import Path
import re,sys,hashlib,json,os
R=Path(__file__).resolve().parent
T=R.parent
def pairs(p):
 d=dict(p)
 assert len(d)==len(p)
 return d
def js(b):return json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:1/0)
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(s):return re.fullmatch('[a-f0-9]{64}',s)
def check():
 a=(R/'OLD_CL1303_RELEASE.json').read_bytes()
 assert a.endswith(b'\\n')
 v=js(a[:-2])
 new=R/'OLD_CL1303_RELEASE_r2.json'
 b=new.read_bytes()
 assert js(b)==v
 assert v['old']['name']=='科研（9）' and v['successor']['thread']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
 assert v['old']['thread']=='01a27474-120c-7171-8551-6a17736d87c1' and v['old']['authorityRelinquished']>v['custody']['handleDisposed']
 assert not v['old']['furtherReservationOrWrite'] and not v['successor']['acceptedByThisRecord']
 c=v['custody']
 assert c['closedVerified'] and c['share']=='None' and c['reservationsFrozen'] and c['oldWriter']=='RELINQUISHED'
 assert c['signalThroughDisposeSeconds']<60 and c['oldWriteCountDuringHandoff']==0 and c['newWriter']=='NOT_EFFECTIVE'
 o=v['owner']
 assert o['messageTime']=='2026-12-15T23:36:27+08:00'
 for name,h in [('source','066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9'),('signed','fd0d99e4e8f7a8a4fbb145f3803ccf76d0d6215cc176c156a2f23309e1a2a334'),('decisionIndex','97c9a4a982fff6e320b2a78f1d05097a2682a1f3a7217abc21f5f896dac1920b')]:
  assert o[name][1]==h and sha((T/o[name][0]).read_bytes())==h
 assert len(v['supportingAdministrativeFiles'])==26
 for p,h in v['supportingAdministrativeFiles']:
  q=(T/p).resolve(strict=True)
  assert q.is_relative_to(T) and 'cl149_seed2_usability_gate' not in q.parts and 'truth_run_01' not in q.parts
  assert sha(q.read_bytes())==h
 assert v['openItems']==[] and [x['system'] for x in v['attempts']]==['wf2026100'+n for n in '678']
 for x in v['attempts']:
  assert x['attempt']==x['system']+'_a01' and x['issuedB'] and not x['startAuthorization']
  assert x['reservation']=='NONE_BY_INCUMBENT' and not x['openReservation'] and x['dispatch']=='NOT_DISPATCHED'
  assert x['starts']==x['confirmedAccesses']==x['unknowns']==0 and x['exit']=='NOT_STARTED'
  assert x['firstSuccess']=='NONE_IN_THIS_SCOPE' and not x['committedAwaitingArchive'] and not x['unsettled']
 j=v['journal']
 assert Path(j['path'])==T/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md' and j['interveningBytes']==0 and j['lastVerifiedPrefix']==j['verifiedChain'][-1]
 assert len(j['verifiedChain'])==2
 for x,suf in zip(j['verifiedChain'],['','_STAMP']):
  p=T/f'cl1227_wf_o4_b_owner_record/PRIVATE_APPEND_VERIFICATION_CL1227{suf}.json'
  assert Path(x['path'])==p and sha(p.read_bytes())==x['sha256']
  f=js(p.read_bytes())
  assert f['afterLen']==x['prefixBytes'] and f['afterSha256']==x['prefixSha256'] and f['afterLast']==x['actualLast']==j['actualLast']
  assert f['prefixUnchanged'] and f['bodyExact'] and f['exclusive'] and f['verifiedReopen']
  assert f['manifestExact' if suf else 'signatureExact']
 assert j['length']==x['prefixBytes'] and j['sha256']==x['prefixSha256']
 r=v['b3']
 assert all(r[t] for t in ['allAttemptSignalsClosed','oldPrefixMatches','interlockClearAtCheck','laterChecksRequired']) and r['controllerExit']==0
 directory=T/'cl286_run_signal'
 found=False
 for sub in directory.iterdir():
  if not sub.name.lower().startswith('attempt_'):continue
  assert sub.is_dir() and sub.resolve()==sub
  files=[p.name.lower() for p in sub.iterdir()]
  if 'running.json' not in files:continue
  start=(sub/'RUNNING.json').read_bytes()
  end=(sub/'ENDED.json').read_bytes()
  for blob,state in [(start,'running'),(end,'ended')]:
   d=js(blob)
   assert d['attempt']==sub.name and d['state']==state and d['line']=='CL286'
  assert d['ended_at'] and type(d['log_after']['bytes'])==int and d['log_after']['bytes']>=0 and digest(d['log_after']['sha256'])
  es=d['cl286_entries']
  assert isinstance(es,list) and all(x['role'] and type(x['number'])==int and x['number']>0 and digest(x['after_sha256']) for x in es)
  assert len(es)==len({x['role'] for x in es})==len({x['number'] for x in es})
  if d['reason']=='completed':
   assert len(es)==15 and {x['role'] for x in es}=={'A1','A2','A3'}|{q+str(i) for q in 'BC' for i in range(1,7)}
  else:assert d['reason']=='terminated' and d['ruling']['path'] and digest(d['ruling']['sha256'])
  assert sub==Path(r['attemptDirectory']) and sha(start)==r['runningSHA256'] and sha(end)==r['endedSHA256'] and d['reason']=='completed'
  found=True
 assert found
 print(sha(b))
if __name__=='__main__':
 if not __debug__:sys.exit(1)
 try:check()
 except BaseException as e:
  import traceback
  print('HOLD',type(e).__name__,[i.lineno for i in traceback.extract_tb(e.__traceback__)])
  sys.exit(1)
