from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'cl1330_keyan10/q6'))
base=(D/'test30.py').read_text('utf8').replace("str(D/'q6')","str(D/'ac2')")
base=base.replace(' counter=A.Counter(db,grant)',""" import receiver30,wire30
 grant.counter_key=fx.issuer
 desk=receiver30.Desk(db,grant,None)
 counter=desk.counter
 endpoint=wire30.Endpoint(desk)
 remote=wire30.Remote(b,endpoint.invoke)""")
for k in ('start','link_reader','reserve_once','acknowledge'):
 base=base.replace('counter.'+k+'(None,','remote.'+k+'(')
base=base.replace(' db.close()',""" if case=='pass':
  assert desk.stage=='exit' and remote.serial==endpoint.serial==6
  args=dict(pid=b.pid,birth=b.birth,verified_outer=True,first_half_sha=r['shared_log_start_line_sha256'],receipt_sha=storage.sha,main_seal_sha=h(b'toy seal'),verified_check=True)
  assert len(receiver30.reconcile(db,grant,**args))==64
  reject(lambda:receiver30.reconcile(db,grant,**dict(args,receipt_sha=h(b'wrong'))))
  reject(lambda:endpoint.invoke(wire([b.fingerprint(),1,'start',[]])))
  print('Desk six signed responses, reconcile PASS, bad receipt and replay refused')
 db.close()""")
src=(D/'synthetic_ac.py').read_text('utf8').replace("exec((D/'test30.py').read_text('utf8').replace(\"str(D/'q6')\",\"str(D/'ac')\"),vars(mod))","exec(base,vars(mod))").replace("D/'ac'","D/'ac2'").replace("D/'ac.tsv'","D/'ac2.tsv'")
assert 'exec(base,' in src
exec(src)
