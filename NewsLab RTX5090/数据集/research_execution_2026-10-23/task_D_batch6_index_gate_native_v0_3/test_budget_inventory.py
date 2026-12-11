"""Small local SQLite fixtures for only the corrected collector boundary."""
import copy,json,sqlite3,time
from pathlib import Path
from budget_inventory import collect,digest,read_database,frozen_content,InventoryRejected
H=Path(__file__).resolve().parent
def main():
 root=H/'collector_tests';root.mkdir();cases=[]
 def db(name,thin=False):
  path=root/(name+'.sqlite3');c=sqlite3.connect(path)
  c.execute('CREATE TABLE metadata(key TEXT,value TEXT)');c.execute("INSERT INTO metadata VALUES('fixture','SYNTHETIC_ISOLATION_ONLY')")
  c.execute('CREATE TABLE events(kind TEXT)')
  if not thin:
   c.execute('CREATE TABLE reservations(token TEXT,stage TEXT,state TEXT,reserved_bytes INTEGER,actual_written_bytes INTEGER)')
   c.execute('CREATE TABLE artifacts(artifact_id TEXT,stage TEXT,actual_allocated_bytes INTEGER)')
   c.execute('CREATE TABLE budgets(stage TEXT,cap INTEGER)')
   c.execute("INSERT INTO reservations VALUES('own','scenes','HELD',8192,4096)")
  c.commit();c.close();return path
 def entry(path,kind='AUTHORITY'):
  d=read_database(path)
  return {'path':str(path),'kind':kind,'schema_sha256':digest(d['schema']),'metadata_sha256':digest(d['metadata']),
   'frozen_content_sha256':digest(frozen_content(d)),'reason':'explicit synthetic fixture','evidence':[{'fixture':'local controlled synthetic SQLite'}]}
 def case(name,fn,expected):
  start=time.time_ns()
  try:
   result=fn();accepted=True;error=None
  except InventoryRejected as e:result=None;accepted=False;error=str(e)
  assert accepted==expected,(name,error)
  cases.append({'case':name,'accepted':accepted,'expected_accept':expected,'error':error,'result':result,'start_ns':start,'finish_ns':time.time_ns()})
 a=db('actual_held');ae=entry(a)
 def counted():
  r=collect([ae],[str(a)]);assert r['unwritten']==4096;return r
 case('authority_unwritten_is_counted',counted,True)
 dead=copy.deepcopy(ae);dead['service_exited']=True
 def exited():
  r=collect([dead],[str(a)]);assert r['unwritten']==4096;return r
 case('service_exited_does_not_release_obligation',exited,True)
 s=db('explicit_snapshot');se=entry(s,'SNAPSHOT')
 def snap():
  r=collect([ae,se],[str(a),str(s)]);assert r['unwritten']==4096;return r
 case('evidenced_snapshot_not_double_counted',snap,True)
 n=db('thin_registry',True);ne=entry(n,'NON_CAPACITY_CONTROL')
 def nonledger():
  r=collect([ae,ne],[str(a),str(n)]);assert r['unwritten']==4096;return r
 case('known_nonledger_not_capacity_ledger',nonledger,True)
 case('unknown_path_fails_closed',lambda:collect([ae],[str(a),str(n)]),False)
 bad=entry(n,'AUTHORITY')
 case('registered_authority_missing_schema_fails_closed',lambda:collect([bad],[str(n)]),False)
 # Preserve raw fixture databases plus full call inputs and outcomes; no production data.
 with (root/'RESULT.json').open('x') as f:json.dump({'status':'PASS_LOCAL_COLLECTOR_ONLY','cases':cases,'inputs':[ae,dead,se,ne,bad]},f,indent=2)
 print(json.dumps({'status':'PASS_LOCAL_COLLECTOR_ONLY','cases':len(cases)}))
if __name__=='__main__':main()
