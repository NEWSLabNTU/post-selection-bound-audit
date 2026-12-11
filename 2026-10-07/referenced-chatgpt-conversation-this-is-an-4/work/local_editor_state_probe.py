"""Read local editor terminal history for these projects only; no execution."""
import json,os,re,sqlite3,hashlib
from pathlib import Path
MATCH=re.compile(r'z_stats|z_mean|z_std|ego_trajs|train_VAE|trajectory_vae|train_wf|real.?skillformer|wayformer',re.I)
SECRET=re.compile(r'password|passwd|secret|api[_-]?key|access[_-]?token|authorization|ssh\s|sshpass',re.I)
def safe(s):return '\n'.join(l for l in s.splitlines() if not SECRET.search(l))
bases=[]
if os.name=='nt':
 h=Path('C:/Users/12254')
 bases=[h/'AppData/Roaming'/x for x in ['Code','Code - Insiders','Cursor']]
else:
 for h in [Path('/home/thsxw'),Path('/home/test'),Path('/root')]:
  bases += [h/x for x in ['.vscode-server/data','.vscode-server-insiders/data']]
records=[];counts=[];errors=[]
for base in bases:
 if not base.is_dir():continue
 databases=[];workspaces=base/'User/workspaceStorage'
 for folder in workspaces.glob('*'):
  index=folder/'workspace.json'
  if not index.is_file():continue
  text=index.read_text(errors='replace')
  if MATCH.search(text):databases.append((folder/'state.vscdb','related_workspace'))
 for folder in [base/'User/globalStorage',base/'User']:
  for name in ['state.vscdb','globalStorage/state.vscdb']: 
   p=folder/name
   if p.is_file():databases.append((p,'global_terminal_history_only'))
 unique={str(p):(p,k) for p,k in databases};seen=0
 for p,kind in unique.values():
  if not p.is_file():continue
  try:
   c=sqlite3.connect(p.resolve().as_uri()+'?mode=ro',uri=True)
   for key,value in c.execute('SELECT key,value FROM ItemTable'):
    if not re.search(r'terminal|history|command|notebook|python',key,re.I):continue
    if isinstance(value,bytes):value=value.decode(errors='replace')
    if not isinstance(value,str) or not MATCH.search(value):continue
    try:d=json.loads(value)
    except ValueError:d=value
    hits=[]
    def walk(x):
     if isinstance(x,dict):
      for a,b in x.items():
       if re.search(r'password|secret|token|credential',str(a),re.I):continue
       walk(b)
     elif isinstance(x,list):
      for b in x:walk(b)
     elif isinstance(x,str) and MATCH.search(x):
      t=safe(x)
      if t:hits.append(t[:10000])
    walk(d)
    if hits:records.append(dict(database=str(p),scope=kind,key=key,relevant_strings=hits));seen+=len(hits)
   c.close()
  except (OSError,sqlite3.Error) as e:errors.append(dict(path=str(p),error=str(e)))
 # Unsaved editor backups can preserve a one-off generation script.
 backups=base/'Backups'
 backups_count=0
 if backups.is_dir():
  for p in backups.glob('**/*'):
   if not p.is_file() or p.is_symlink() or p.stat().st_size>1000000:continue
   b=p.read_bytes()
   if b'\0' in b[:2000]:continue
   text=b.decode(errors='replace')
   if not re.search(r'z_stats|ego_trajs|train_VAE|trajectory_vae',text,re.I):continue
   records.append(dict(path=str(p),scope='unsaved_source_backup',SHA256=hashlib.sha256(b).hexdigest(),relevant_text=safe(text)[:30000]));backups_count+=1
 counts.append(dict(base=str(base),state_databases=len(unique),relevant_terminal_strings=seen,relevant_unsaved_backups=backups_count))
print(json.dumps(dict(platform=os.name,records=records,scanned_editor_state=counts,errors=errors,new_sealed_recording_access=False,model_forward=False,history_commands_never_executed=True),ensure_ascii=False))
