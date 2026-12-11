"""Read relevant local training history; do not execute history or import models."""
import datetime,hashlib,json,os,re,sqlite3
from pathlib import Path

MATCH=re.compile(r'z_stats|z_mean|z_std|latent.?stat|ego_trajs|train_VAE|trajectory_vae|train_wf|real.?skillformer|wayformer',re.I)
SECRET=re.compile(r'password|passwd|secret|api[_-]?key|access[_-]?token|authorization|ssh\s|sshpass',re.I)
def clean(text):
 return '\n'.join(line for line in text.splitlines() if not SECRET.search(line))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
records=[];errors=[];homes=[];environments=[];history_versions=[];direct_files=[]
def record(path,kind,text,extra=None):
 if not MATCH.search(text):return
 filtered=clean(text)
 if MATCH.search(filtered):records.append(dict(path=str(path),kind=kind,relevant_text=filtered[:30000],**(extra or {})))

if os.name=='nt':homes=[Path('C:/Users/12254')]
else:
 homes=[p for p in [Path('/home/thsxw'),Path('/home/test'),Path('/root')] if p.is_dir()]
for home in homes:
 histories=[home/x for x in ['.bash_history','.zsh_history','.python_history','.local/share/fish/fish_history']]
 if os.name=='nt':histories += [home/'AppData/Roaming/Microsoft/Windows/PowerShell/PSReadLine/ConsoleHost_history.txt',home/'AppData/Roaming/Microsoft/PowerShell/PSReadLine/ConsoleHost_history.txt']
 for path in histories:
  if not path.is_file():continue
  try:
   lines=path.read_text(encoding='utf-8-sig',errors='replace').splitlines()
   # Preserve matching logical lines only; never expose unrelated shell commands.
   relevant=[dict(line=i+1,text=clean(line)) for i,line in enumerate(lines) if MATCH.search(line) and clean(line)]
   records.append(dict(path=str(path),kind='shell_or_python_history',file_SHA256=digest(path),relevant_lines=relevant))
  except OSError as e:errors.append(dict(path=str(path),error=str(e)))
 for path in (home/'.ipython').glob('profile_*/history.sqlite'):
  try:
   c=sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)
   columns={r[1] for r in c.execute('PRAGMA table_info(history)')}
   source='source_raw' if 'source_raw' in columns else 'source'
   count=0
   for session,line,text in c.execute('SELECT session,line,'+source+' FROM history'):
    if MATCH.search(text):record(path,'IPython_input_history',text,dict(session=session,line=line));count+=1
   c.close();environments.append(dict(path=str(path),kind='historical_IPython_database',matching_inputs=count))
  except (OSError,sqlite3.Error) as e:errors.append(dict(path=str(path),error=str(e)))
 # Environment locations only; no runtime import, dependency installation or execution.
 envfile=home/'.conda/environments.txt'
 if envfile.is_file():environments.append(dict(path=str(envfile),kind='conda_environment_registry',locations=[x for x in envfile.read_text(errors='replace').splitlines() if x and not SECRET.search(x)]))
 for parent in [home/'miniconda3/envs',home/'anaconda3/envs',home/'.local/share/mamba/envs']:
  if parent.is_dir():environments.append(dict(path=str(parent),kind='installed_environment_names',names=[p.name for p in parent.iterdir() if p.is_dir()]))
 # Recover editor snapshots only for the relevant projects or latent-statistics scripts.
 editors=[home/'.vscode-server/data/User/History',home/'.vscode/History']
 if os.name=='nt':editors += [home/'AppData/Roaming/Code/User/History',home/'AppData/Roaming/Cursor/User/History']
 for editor in editors:
  if not editor.is_dir():continue
  for index in editor.glob('*/entries.json'):
   try:
    d=json.loads(index.read_text());resource=d.get('resource','')
    if not MATCH.search(resource):continue
    entries=[]
    for entry in d.get('entries',[]):
     name=entry.get('id','');p=index.parent/name
     if Path(name).name!=name or not p.is_file() or p.stat().st_size>2000000:continue
     text=p.read_text(errors='replace');hits=[]
     for i,line in enumerate(text.splitlines()):
      if MATCH.search(line) or ('torch.save' in line and 'std' in text):
       safe=clean(line)
       if safe:hits.append(dict(line=i+1,text=safe))
     entries.append(dict(resource=resource,path=str(p),timestamp=entry.get('timestamp'),SHA256=digest(p),matches=hits))
    history_versions.extend(entries)
   except (OSError,ValueError) as e:errors.append(dict(path=str(index),error=str(e)))
 # Inline one-off z-statistics scripts/notebooks often live at the home root.
 candidates=list(home.glob('*.py'))+list(home.glob('*.ipynb'))+list(home.glob('*.sh'))+list(home.glob('*.log'))
 for p in candidates:
  try:
   if p.stat().st_size>2000000:continue
   text=p.read_text(errors='replace')
   if p.suffix=='.ipynb':text='\n'.join(''.join(x.get('source',[])) for x in json.loads(text).get('cells',[]) if x.get('cell_type')=='code')
   if MATCH.search(text):
    direct_files.append(dict(path=str(p),SHA256=digest(p),matched_lines=[dict(line=i+1,text=clean(line)) for i,line in enumerate(text.splitlines()) if MATCH.search(line) and clean(line)]))
  except (OSError,ValueError) as e:errors.append(dict(path=str(p),error=str(e)))

out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),platform=os.name,homes_searched=[str(x) for x in homes],history_records=records,environment_locations=environments,editor_snapshots=history_versions,home_root_scripts=direct_files,errors=errors,
 scope='related local shell/IPython/editor histories and root-level scripts only',new_or_sealed_recording_access=False,model_import=False,model_forward=False,training=False,history_commands_never_executed=True)
print(json.dumps(out,ensure_ascii=False))
