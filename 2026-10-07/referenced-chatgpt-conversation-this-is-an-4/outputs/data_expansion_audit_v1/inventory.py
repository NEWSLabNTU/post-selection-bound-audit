"""Filename/stat-only recording inventory: never open any raw DB contents."""
import os,sys,re,json,time,hashlib
from pathlib import Path
PATTERN=re.compile(r'^(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?\.db$')
PRUNE={'.git','__pycache__','node_modules','site-packages','sensor_blobs','torch271','ssh_deps','plot_deps','env','envs','venv','.venv','miniconda3','anaconda3','conda','pip','models--','Windows','Program Files','Program Files (x86)'}
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.partial');q.write_text(json.dumps(v,indent=2),encoding='utf-8');q.replace(p)
def main(host,roots,out):
 start=time.time();rows=[];archives=[];errors=[];visited=set();directories=0
 for root in roots:
  root=Path(root)
  if not root.exists():continue
  for directory,subdirs,files in os.walk(root,followlinks=False,onerror=lambda e:errors.append(str(e))):
   subdirs[:]=[d for d in subdirs if d not in PRUNE and not d.startswith('models--')];directories+=1
   for name in files:
    p=Path(directory)/name
    if name.endswith('.db'):
     match=PATTERN.match(name)
     if not match:continue
     try:
      resolved=str(p.resolve());st=p.stat()
      if resolved in visited:continue
      visited.add(resolved);parts=[x.lower() for x in p.parts];split=next((x for x in ['mini','val','train','trainval','test'] if x in parts),'unknown')
      rows.append(dict(host=host,path=str(p.absolute()),resolved_path=resolved,filename=name,group=match.group(1),bytes=st.st_size,mtime_ns=st.st_mtime_ns,split_path_hint=split,inode=st.st_ino,device=st.st_dev,raw_content_read=False))
     except OSError as e:errors.append(str(e))
    elif ('nuplan' in name.lower() or 'nuplan' in str(directory).lower()) and name.endswith(('.zip','.tar','.tar.gz','.tgz')):
     try:archives.append(dict(path=str(p.absolute()),bytes=p.stat().st_size))
     except OSError as e:errors.append(str(e))
 write(out,dict(host=host,roots=roots,rows=rows,archives=archives,errors=errors,physical_files=len({(r['device'],r['inode']) for r in rows}),file_rows=len(rows),unique_recordings=len({r['group'] for r in rows}),directories_visited=directories,seconds=time.time()-start,raw_DB_opened=False,confirmation_contents_opened=False,complete=True,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()))
 print('INVENTORY_COMPLETE',host,len(rows),len({r['group'] for r in rows}),flush=True)
if __name__=='__main__':main(sys.argv[1],json.loads(sys.argv[2]),sys.argv[3])
