import base64,datetime,hashlib,json,pathlib,shutil,stat,subprocess,sys

BASE=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder')
EXPECTED=481355378818
def now(): return datetime.datetime.now().astimezone().isoformat()
def run(args):
    p=subprocess.run(args,capture_output=True,text=True)
    return dict(args=args,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)
def emit(kind,row): print(kind,json.dumps(row),flush=True)
def main(encoded):
    snapshot=json.loads(base64.b64decode(encoded))
    assert snapshot['status']=='PASS' and not snapshot['problems']
    files=snapshot['files']; dirs=snapshot['directories']
    assert len(files)==40 and len(dirs)==20
    assert len({r['path'] for r in files})==40 and len({r['path'] for r in dirs})==20
    assert BASE.resolve()==BASE and BASE.is_dir() and not BASE.is_symlink()
    assert {x.name for x in BASE.iterdir()}=={pathlib.Path(r['path']).name for r in dirs}
    before=dict(time=now(),file_bytes=0,directories=[],files=[])
    for row in dirs:
        d=pathlib.Path(row['path'])
        assert d.parent==BASE and d.resolve()==d and d.is_dir() and not d.is_symlink()
        assert {x.name for x in d.iterdir()}=={'0.h5','file_list.pkl'}
        checked=run(['stat','-c','%s','--',str(d)])
        assert checked['returncode']==0 and checked['stdout'].strip()=='4096' and not checked['stderr']
        before['directories'].append(dict(path=str(d),bytes=4096))
    for row in files:
        f=pathlib.Path(row['path'])
        assert BASE in f.parents and f.parent.parent==BASE and f.name in ('0.h5','file_list.pkl')
        assert f.resolve()==f and not f.is_symlink()
        s=f.lstat()
        assert stat.S_ISREG(s.st_mode)
        assert (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)==(row['device'],row['inode'],row['bytes'],row['mtime_ns']),str(f)
        before['file_bytes']+=s.st_size
        before['files'].append(dict(path=str(f),bytes=s.st_size))
    assert before['file_bytes']==EXPECTED
    for row in before['files']: emit('PLANNED_DELETE',row)
    for row in before['directories']: emit('PLANNED_RMDIR',row)
    fuser=shutil.which('fuser'); assert fuser
    before['fuser']=run([fuser,'-v']+[r['path'] for r in files])
    assert before['fuser']['returncode']==1 and not before['fuser']['stdout'].strip() and not before['fuser']['stderr'].strip(),'open-file check not clear'
    before['df']=run(['df','-B1','/mnt/evo']); assert before['df']['returncode']==0
    emit('DELETE_PREFLIGHT_PASS',before)
    # No deletion above this line. All 40 file and 20 directory gates passed.
    deleted=[]
    for row in files:
        f=pathlib.Path(row['path']); s=f.lstat()
        assert not f.is_symlink() and f.resolve()==f and stat.S_ISREG(s.st_mode)
        assert (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)==(row['device'],row['inode'],row['bytes'],row['mtime_ns'])
        event=dict(time=now(),kind='file',path=str(f),before_bytes=s.st_size)
        command=run(['rm','--',str(f)])
        event.update(command=command,completed_at=now())
        emit('DELETE_LOG',event)
        assert command['returncode']==0 and not f.exists(), 'file removal failed'
        deleted.append(event)
    for row in dirs:
        d=pathlib.Path(row['path'])
        assert d.parent==BASE and d.resolve()==d and d.is_dir() and not d.is_symlink()
        assert not list(d.iterdir()),'directory no longer empty'
        event=dict(time=now(),kind='directory',path=str(d),before_bytes=d.lstat().st_size)
        command=run(['rmdir','--',str(d)])
        event.update(command=command,completed_at=now())
        emit('DELETE_LOG',event)
        assert command['returncode']==0 and not d.exists(),'empty directory removal failed'
        deleted.append(event)
    after=dict(time=now(),df=run(['df','-B1','/mnt/evo']),ls=run(['ls','-la','--',str(BASE)]),base_exists=BASE.is_dir(),base_members=sorted(x.name for x in BASE.iterdir()))
    assert after['base_exists'] and not after['base_members']
    assert after['df']['returncode']==after['ls']['returncode']==0
    emit('DELETE_RESULT',dict(status='PASS',deleted_files=40,deleted_directories=20,deleted_file_bytes=EXPECTED,before=before,after=after))
if __name__=='__main__': main(sys.argv[1])
