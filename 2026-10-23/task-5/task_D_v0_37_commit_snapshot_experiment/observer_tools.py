"""Test-only read snapshots. Does not write inside any recording root."""
import hashlib,json,os,sys,tempfile,time
from pathlib import Path
def save(path,obj):
    with Path(path).open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
def snapshot(root,phase,commit=None):
    root=Path(root);start=time.time_ns();entries=[root,*sorted(root.rglob('*'))]
    assert not any(x.is_symlink() for x in entries)
    rows=[];tree=hashlib.sha256();stable=True
    for p in entries:
        st=p.stat();rel=p.relative_to(root).as_posix()
        r={'path':rel,'kind':'directory' if p.is_dir() else 'file','logical':st.st_size,'allocated':st.st_blocks*512,
           'mtime_ns':st.st_mtime_ns,'ctime_ns':st.st_ctime_ns,'inode':st.st_ino}
        if p.is_file():
            h=hashlib.sha256();tree.update(rel.encode()+b'\0')
            with p.open('rb') as f:
                for b in iter(lambda:f.read(1<<20),b''):h.update(b);tree.update(b)
            r['sha256']=h.hexdigest();end=p.stat()
            stable &= (st.st_size,st.st_blocks,st.st_mtime_ns,st.st_ctime_ns,st.st_ino)==(end.st_size,end.st_blocks,end.st_mtime_ns,end.st_ctime_ns,end.st_ino)
        rows.append(r)
    stable &= entries==[root,*sorted(root.rglob('*'))]
    for p,r in zip(entries,rows):
        end=p.stat()
        stable &= (r['logical'],r['allocated'],r['mtime_ns'],r['ctime_ns'],r['inode'])==(end.st_size,end.st_blocks*512,end.st_mtime_ns,end.st_ctime_ns,end.st_ino)
    # Read already-loaded state only; never call gettempdir or create a tempdir.
    owners=[]
    if phase=='IMMEDIATELY_AFTER_REAL_COMMIT_RETURN':
        for name,module in list(sys.modules.items()):
            if not name.startswith('torch.') or module is None:continue
            for attr,value in list(vars(module).items()):
                if isinstance(value,tempfile.TemporaryDirectory):
                    owners.append({'module':name,'module_file':getattr(module,'__file__',None),'attribute':attr,
                      'temporary_directory_name':str(value.name)})
    result={'phase':phase,'root':str(root),'pid':os.getpid(),'started_ns':start,'finished_ns':time.time_ns(),
      'rows':rows,'allocated':sum(r['allocated'] for r in rows),'file_tree_sha256':tree.hexdigest(),
      'stable_during_reads':stable,'commit':commit,'tempfile_cached_tempdir':tempfile.tempdir,
      'environment':{k:os.environ.get(k) for k in ('TMPDIR','TMP','TEMP','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR')},
      'loaded_torch_temporary_directory_owners':owners}
    if commit:
        result['snapshot_tree_equals_real_commit_request']=tree.hexdigest()==commit['request']['sha256']
        result['snapshot_allocated_equals_real_commit_request']=result['allocated']==commit['request']['actual_allocated_bytes']
        assert result['snapshot_tree_equals_real_commit_request'] and result['snapshot_allocated_equals_real_commit_request']
    assert stable
    return result
def diff(before,after):
    b={r['path']:r for r in before['rows']};a={r['path']:r for r in after['rows']}
    return {'root':before['root'],'allocated_before':before['allocated'],'allocated_after':after['allocated'],
      'allocated_difference':before['allocated']-after['allocated'],'tree_before':before['file_tree_sha256'],
      'tree_after':after['file_tree_sha256'],'removed':[b[k] for k in sorted(b.keys()-a.keys())],
      'added':[a[k] for k in sorted(a.keys()-b.keys())],
      'changed':[{'path':k,'before':b[k],'after':a[k]} for k in sorted(a.keys()&b.keys()) if b[k]!=a[k]]}
