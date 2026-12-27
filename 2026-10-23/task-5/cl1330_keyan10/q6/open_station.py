"""Provision the sole desktop journal without a reservation or a signer."""
from pathlib import Path
import sqlite3, os, hashlib, sys, json, datetime
D=Path(__file__).resolve().parent
T=D.parents[1]
Q=T/'cl1330_hp_origin'
P=T/'cl1005_multi_object_autobot_dev/heldout_port'
L=T/'cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md'
S=D/'station'
def verify(p,h):
    b=p.read_bytes()
    if hashlib.sha256(b).hexdigest()!=h:raise ValueError(p)
    return b
def install():
    if not sys.flags.isolated or not sys.dont_write_bytecode: raise RuntimeError
    os.umask(0o077)
    pins={
      D/'OWNER.txt':'8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069',
      D/'REQUEST.txt':'0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d',
      L:'1364f4d204e2f04d1effc3162169c31eaad543b74c79cf8b09a8410414b2099e',
      P/'cl1330_q6/records/CL253_Q6_ATTEST_08.txt':'c641246f3bfc6f5f3b596663378c6ec7f924d9bee8ec343b457c856823e85820',
      P/'code/launch/ho_access_log.py':'3d70a151270ed7031670d45c8c094c9d06b8b4d68839340826ab5df83b3fa57d',
      Q/'ac2.tsv':'29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416',
      D/'authority30.py':'ad342d954318fee435ce5165c16cd0b086bdac9232d8eda625729904dc522b55',
      D/'receiver30_r2.py':'5117c6cb020102283febfac90630a3218177b8a0d2d353397925edef93bd2771',
      D/'pc_register30.py':'0c4ee3fb91141a4b03de9aa71473663b4052a0f413c06195298e55fc3e235901'}
    for p,h in pins.items():verify(p,h)
    for line in (Q/'ac2.tsv').read_text().splitlines():
        h,n=line.split('\t')
        verify(Q/'ac2'/n,h)
    import ast
    definitions=ast.parse((D/'pc_register30.py').read_bytes())
    schema,=[ast.literal_eval(node.value) for node in definitions.body if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='SCHEMA']
    S.mkdir(mode=0o700)
    path=S/'external.sqlite'
    with path.open('xb'):pass
    db=sqlite3.connect(path.as_uri()+'?mode=rw',uri=True,isolation_level='IMMEDIATE')
    db.executescript("""PRAGMA synchronous=FULL; PRAGMA foreign_keys=ON;
    BEGIN IMMEDIATE;
    CREATE TABLE evaluation(quota PRIMARY KEY,identity,run UNIQUE,binding,plan,start_line,mkdir_ticket,file_ticket,state,reader_link,receipt);
    CREATE TABLE journal(run,tag,body,acknowledgment,proof,UNIQUE(run,tag));
    CREATE TABLE counted(sequence INTEGER PRIMARY KEY,run,operation,ticket UNIQUE);
    CREATE TABLE external30(run,kind,body,proof,UNIQUE(run,kind));"""+schema+"COMMIT;")
    print(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat())
    print('views',len(pins),'ac2',27,'prior',len(verify(L,pins[L])))
    counts={n:db.execute('SELECT count(*) FROM '+n).fetchone()[0] for n in ('evaluation','journal','counted','external30','intent30','events30')}
    db.close()
    print(counts,'signatures 0','no reservation')
    print('journal',hashlib.sha256(path.read_bytes()).hexdigest())
    with (S/'roots.json').open('x') as out:
        json.dump({p.relative_to(T).as_posix():h for p,h in pins.items()},out,sort_keys=True)
        out.flush();os.fsync(out.fileno())
if __name__=='__main__':install()
