"""Offline only. Fixed AB29K01 foreground custody under original reservation."""
from pathlib import Path
import ast,hashlib
B=Path(__file__).resolve().parent
START=B.parent/'r4'/'AB29K01'/'start.sh'
STATUS=START.with_name('status.sh')
def sha(raw): return hashlib.sha256(raw).hexdigest()
def make():
 src=START.read_bytes()
 assert sha(src)=='2b589c55cb1e0bc67568bb216bea6ff041595289fc15b8f3d3f9805a2e30f939'
 assert sha(STATUS.read_bytes())=='25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e'
 head,code=src.decode('ascii').split("<<'AB_METER_PC'\n")
 head+="<<'AB_METER_PC'\n"
 code=code.removesuffix('AB_METER_PC\n')
 watch=ast.literal_eval(ast.parse(code).body[-1].exc.args[0].args[1])
 assert watch== (code[:code.index('\nraise SystemExit(main("start"')]+'\nraise SystemExit(main("watch"))\n').encode('ascii')
 # Only the existing functions through watch are needed. No tmux creation.
 prefix=code[:code.index('def begin(raw):')]
 old=" save('reserved',{'at':time.time_ns()})"
 new=""" global acquired
 save('reserved',{'at':time.time_ns(),'supervisor':os.getpid(),'identity':identity(os.getpid())})
 acquired=True"""
 assert prefix.count(old)==1
 prefix=prefix.replace(old,new)
 suffix="""
WATCH='__WATCH__'
acquired=False
def unoccupied():
 for part in ('reserved','began','end','hold'):
  for ext in ('.new','.json'):
   try: (ADMIN/(part+ext)).lstat()
   except FileNotFoundError:continue
   raise FileExistsError()
def foreground():
 os.umask(0o077)
 need(os.getuid()==os.geteuid()!=0 and os.uname().nodename.split('.')[0]=='newslab-server-241')
 checked(ROOT,True)
 checked(ADMIN,True)
 need(ID=='AB29K01' and get('tmux')=={'rc':0})
 issued=get('issued')
 need(set(issued)=={'at','watch_sha'} and type(issued['at']) is int and issued['watch_sha']==WATCH)
 source=ADMIN/'watch.py'
 checked(source)
 need(digest(source.read_bytes())==WATCH)
 unoccupied()
 watch()
 return inspect_end(get('end'))
def run():
 try:
  result=foreground()
 except Exception:
  if acquired:
   try:save('hold',dict(at=time.time_ns()))
   except Exception:pass
  result=dict(state='ADMIN_HOLD')
 print(dumps(dict(result,attempt=ID,bind=PIN)).decode('ascii'),flush=True)
 return int(result['state']!='COMPLETE')
raise SystemExit(run())
""".replace('__WATCH__',sha(watch))
 code=prefix+suffix
 compile(code,'AB29K01','exec')
 return (head+code+'AB_METER_PC\n').encode('ascii'),watch
if __name__=='__main__':
 raw,watch=make()
 path=B/'foreground.sh'
 with path.open('xb') as stream:stream.write(raw)
 assert path.read_bytes()==raw
 print('original watch',sha(watch))
 print('foreground',len(raw),sha(raw))
