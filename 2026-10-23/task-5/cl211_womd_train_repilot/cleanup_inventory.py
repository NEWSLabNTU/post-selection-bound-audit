import pathlib,json,os,stat,collections,subprocess,hashlib,shutil
R=pathlib.Path('/mnt/evo/thsxw/womd_train');L=R/'cl211_logs'
e=json.loads((L/'full_exit.json').read_text())
assert e['done']<100 and e['free_bytes']<100000000000,'NO_CONFIRMED_SPACE_PAUSE'
roots=[R/n for n in ('repilot_b','cache_v1','converted_v1','pilot')]
manifest=[]; summary=[]
for root in roots:
 assert root.resolve()==root and root.is_dir() and not root.is_symlink()
 rows=[]; groups=collections.Counter(); other=[]
 for p in sorted(root.rglob('*')):
  assert not p.is_symlink(),str(p)
  st=p.stat();assert stat.S_ISREG(st.st_mode) or stat.S_ISDIR(st.st_mode)
  row=dict(path=str(p),bytes=st.st_size,kind='file' if p.is_file() else 'directory',mtime_ns=st.st_mtime_ns,ino=st.st_ino)
  rows.append(row)
  if p.is_file():
   key=str(p.parent.relative_to(root));groups[key]+=1
   if not p.name.startswith('sd_'):other.append(str(p.relative_to(root)))
 files=[r['path'] for r in rows if r['kind']=='file']
 occupied=[]
 for i in range(0,len(files),100):
  q=subprocess.run(['fuser','--']+files[i:i+100],capture_output=True,text=True)
  assert q.returncode in (0,1),(q.returncode,q.stderr)
  if q.returncode==0:occupied.append(dict(stdout=q.stdout,stderr=q.stderr))
 assert not occupied,'FILES_IN_USE'
 manifest.extend(rows)
 summary.append(dict(root=str(root),files=len(files),directories=sum(r['kind']=='directory' for r in rows),bytes=sum(r['bytes'] for r in rows if r['kind']=='file'),groups=dict(groups),non_scene_files=other))
with (L/'cleanup_inventory.json').open('x') as f:json.dump(dict(roots=[str(p) for p in roots],entries=manifest),f,indent=2)
print('CLEANUP_INVENTORY',json.dumps(dict(summary=summary,free_bytes=shutil.disk_usage('/mnt/evo').free)))
