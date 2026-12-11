from pathlib import Path
import hashlib,json,datetime,subprocess,sys,os
C=Path(__file__).resolve().parent;B=C.parent;W=B.parent;R=C/'records';P=B/'amendment04_revision09_cl579a_n_r2c'
F=W/'cl579d_cl286_n_launch_ruling_v2/LAUNCH_CL286_N_R2C_v2.md'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2);f.flush();os.fsync(f.fileno())
specs=[('P1','p14_native_driver.py',"assert [r['receipt']['role']",'generation 1 ack_timeout, five ordered receipts, C1 ack None','C1 ack changes from None to object'),('P2','p14_native_driver.py','if observed!=expected:raise','generation 2 completed, unchanged run_id, all post-call states match','generation changes 2 to 1'),('P3','p14_native_driver.py',"assert caught=='same receipt key",'two negatives, zero RPCs, one intent each','rpc_calls changes empty to one item'),('P4','n_payload/p14_compare.py',"assert len(g)==wanted['draws_per_share']",'all seed expectations, exact slices, positive P32, expected NPZ bytes','one draw count decremented by 1'),('P5','p14_native_driver.py',"assert sha(formal)==self.a['formal_log_sha256']",'formal SHA unchanged; initial number 46 validated by approval; identical bytes imply same final number','one formal byte changes'),('P6','n_payload/p14_common.py',"if p.suffix.lower() in ('.h5','.hdf5')",'zero real HDF5 opens; successful run plus no guard rejection evidence','allowed path suffix changes to .h5; guard raises before open')]
rows=[]
for prop,name,needle,positive,negative in specs:
 path=P/name;lines=path.read_text(encoding='utf-8').splitlines();hits=[i for i,s in enumerate(lines,1) if needle in s];assert hits
 rows.append(dict(property=prop,script=str(path),sha256=sha(path),lines=hits,source='CL579d section 6 and bound r2c assertions',must_pass=positive,single_field_must_fail=negative,why_fails='The cited equality/guard rejects this mutation. No mutation is made to the live package.'))
plan=C/'ACCEPTANCE_PLAN.json';save(plan,dict(properties=rows,scope='N synthetic run; no truth opens',P6_evidence='Preparation stderr and remote run.log guard records; read-only collection after completion; no write to remote outside driver.',limitations='Positive/negative rows describe assertion witnesses, not a new live injection test. Prior substitute tests remain as delivered.'))
save(R/'PLAN_IDENTITY.json',dict(path=str(plan),sha256=sha(plan),recorded_at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()))
save(R/'REASONS.json',dict(current_claims='CLAIMS_LAUNCH_CL286_N_R2C_v2_2.txt matches current ruling; unsuffixed receipt refers to superseded draft',review='No concrete blocking contradiction established for current launch prerequisites. Historical r1 walk is superseded by r2c delta. Gate record mentions report under package; actual report is parent path as authoritative C01. This is a background path typo, not a changed input.',server_observations=json.loads((R/'STEP1.json').read_bytes())))
commands=[('approval',[sys.executable,'-B',str(P/'approve_n_r2.py'),'--ruling',str(F),'--ruling-sha',sha(F),'--hours','6','--cl308-window-released','--output',str(P/'APPROVAL_N_R2C_01.json')]),('driver',[sys.executable,'-B',str(P/'p14_native_driver.py'),'--approval',str(P/'APPROVAL_N_R2C_01.json')])]
for name,argv in commands:
 save(R/(name+'.before.json'),dict(argv=argv,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),script_sha256=sha(Path(argv[2]))))
 with (R/(name+'.stdout.txt')).open('xb') as out,(R/(name+'.stderr.txt')).open('xb') as err:
  done=subprocess.run(argv,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 save(R/(name+'.after.json'),dict(rc=done.returncode,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),script_sha256=sha(Path(argv[2]))))
 print(json.dumps(dict(stage=name,rc=done.returncode)),flush=True)
 if done.returncode:raise SystemExit(done.returncode)
