"""Metadata-only inventory of local WSL migration/source backups."""
import datetime,json,os,re,winreg
from pathlib import Path
profile=Path('C:/Users/12254')
registry=[];errors=[]
try:
 with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows\CurrentVersion\Lxss') as key:
  for i in range(winreg.QueryInfoKey(key)[0]):
   name=winreg.EnumKey(key,i)
   with winreg.OpenKey(key,name) as sub:
    values={}
    for j in range(winreg.QueryInfoKey(sub)[1]):
     k,v,_=winreg.EnumValue(sub,j)
     if k in ['DistributionName','BasePath','DefaultUid','Version','VhdFileName']:values[k]=v
    registry.append(values)
except OSError as e:errors.append(str(e))

roots=[profile/'Downloads',profile/'Desktop',profile/'Documents',profile/'OneDrive',Path('D:/'),Path('E:/')]
excluded={'.git','node_modules','site-packages','miniconda3','anaconda3','envs','.cache','.venv','venv','Codex','nuplan-v1.1','maps','sensor_blobs','data','datasets','$RECYCLE.BIN','System Volume Information','Windows','Program Files','Program Files (x86)','SteamLibrary','WindowsApps','WeChat Files','Tencent Files','QQ Files'}
archive_pattern=re.compile(r'skillformer|wayformer|ubuntu|wsl|linux|ext4|backup|migration|迁移|备份',re.I)
found=[];project_dirs=[];history_backups=[]
for root in roots:
 if not root.is_dir():continue
 for directory,dirs,names in os.walk(root,followlinks=False,onerror=lambda e:errors.append(str(e))):
  parent=Path(directory);depth=len(parent.relative_to(root).parts)
  dirs[:]=[d for d in dirs if d not in excluded and not (parent/d).is_symlink()]
  if depth>7:dirs[:]=[]
  for d in dirs:
   if re.search(r'skillformer|wayformer|wsl|ubuntu|迁移|备份',d,re.I):project_dirs.append(str(parent/d))
  for name in names:
   p=parent/name
   if p.is_symlink():continue
   # Raw DBs, arrays, caches, checkpoints and model weights are not opened.
   is_archive=(name.lower().endswith(('.tar','.tar.gz','.tgz','.zip','.7z','.vhdx','.vhd','.wsl')) and archive_pattern.search(name))
   is_z_script=bool(re.search(r'(z.*stat|latent.*stat|stat.*latent).*\.(py|ipynb)$',name,re.I))
   if is_archive or is_z_script:
    try:s=p.stat();found.append(dict(path=str(p),bytes=s.st_size,mtime_ns=s.st_mtime_ns,kind='archive_metadata' if is_archive else 'latent_statistics_script'))
    except OSError as e:errors.append(str(e))
for base in [profile/'AppData/Roaming/Code',profile/'AppData/Roaming/Code - Insiders',profile/'AppData/Roaming/Cursor']:
 if not base.is_dir():continue
 for p in base.glob('User/**/History'):
  if p.is_dir():history_backups.append(str(p))
ps=profile/'AppData/Roaming/Microsoft/Windows/PowerShell/PSReadLine'
if ps.is_dir():history_backups.extend(str(p) for p in ps.glob('*history*') if p.is_file())
# Look for former Store-installed WSL disks by metadata only; never mount/open them.
packages=profile/'AppData/Local/Packages'
if packages.is_dir():
 for package in packages.iterdir():
  if not re.search(r'Ubuntu|Debian|Canonical',package.name,re.I):continue
  for p in (package/'LocalState').glob('*.vhdx'):
   s=p.stat();found.append(dict(path=str(p),bytes=s.st_size,mtime_ns=s.st_mtime_ns,kind='old_Store_WSL_disk_metadata_only'))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),user_confirmed_same_computer_renamed_or_WSL_migrated=True,WSL_registry=registry,roots_searched=[str(r) for r in roots if r.is_dir()],source_or_migration_artifact_metadata=found,relevant_project_directory_names=project_dirs,editor_or_shell_history_locations=history_backups,errors=errors,files_content_not_read=True,new_sealed_data_access=False,disk_image_mount=False,model_forward=False)
print(json.dumps(out,ensure_ascii=False))
