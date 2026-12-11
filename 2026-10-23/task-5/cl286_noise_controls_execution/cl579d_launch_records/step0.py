from pathlib import Path
import hashlib,json,sys,traceback
C=Path(__file__).resolve().parent;R=C/'records';R.mkdir();B=C.parent;W=B.parent
P=B/'amendment04_revision09_cl579a_n_r2c';F=W/'cl579d_cl286_n_launch_ruling_v2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,observed,expected):
 print(json.dumps(dict(name=name,observed=observed,expected=expected)),flush=True)
 if observed!=expected:raise ValueError(name)
original=sys.stdout;error=sys.stderr
with (R/'step0.stdout.txt').open('x',encoding='utf-8') as out,(R/'step0.stderr.txt').open('x',encoding='utf-8') as err:
 sys.stdout=out;sys.stderr=err
 try:
  expected='41fe63d98c2e69a0938c64252ba253a2c8bb14eac3f296cbdcbc41633cbf7d08'
  check('ruling SHA',sha(F/'LAUNCH_CL286_N_R2C_v2.md'),expected)
  receipt=F/'CLAIMS_LAUNCH_CL286_N_R2C_v2_2.txt';text=receipt.read_text(encoding='utf-8')
  check('current CLAIMS last line',text.strip().splitlines()[-1],'RESULT: PASS')
  check('current CLAIMS SHA',text.split('draft sha256 after fill: ')[1].splitlines()[0],expected)
  manifest=B/'SHA256SUMS_CL286_CL579A_N_R2C.txt'
  check('manifest SHA',sha(manifest),'4c3f0b20c926ee7e1ef642b60434f3b327fbfe99c8c2d3b53ac2364a3b337c97')
  rows=manifest.read_text(encoding='utf-8').splitlines()
  for line in rows:
   h,n=line.split('  ',1);check(n,sha(Path(n)),h)
  check('approval script',sha(P/'approve_n_r2.py'),'a34b89641972fd433f7f9940edc792db03160431a3e9de716a6979ba7c183fbb')
  check('driver script',sha(P/'p14_native_driver.py'),'08fb068c79d4982536f3a168e3b65273ed27a3651119ac055700d99a25646cb9')
  check('run records',list(map(str,P.glob('n_resume_records_cl579a*'))),[])
  check('approval exists',(P/'APPROVAL_N_R2C_01.json').exists(),False)
  with (R/'STEP0.json').open('x') as f:json.dump(dict(passed=True,manifest_lines=len(rows),receipt=str(receipt)),f)
 except BaseException:
  traceback.print_exc();raise
 finally:sys.stdout=original;sys.stderr=error
print('STEP0_OK')
