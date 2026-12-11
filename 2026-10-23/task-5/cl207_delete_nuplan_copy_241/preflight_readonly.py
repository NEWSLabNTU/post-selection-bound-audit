import base64,collections,datetime,hashlib,json,pathlib,re,shutil,stat,subprocess,sys

BASE=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder')
EXPECTED_TOTAL=481355460738

def run(args):
    p=subprocess.run(args,capture_output=True,text=True)
    print('READ_COMMAND',json.dumps(args),flush=True)
    print(p.stdout,end='',flush=True)
    if p.stderr: print('COMMAND_STDERR',p.stderr,flush=True)
    return dict(args=args,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)

def main(encoded):
    blob=base64.b64decode(encoded)
    assert hashlib.sha256(blob).hexdigest()=='5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db'
    items=[]
    for line in blob.decode().splitlines():
        match=re.fullmatch(r'([0-9a-f]{64})  (train-s02-batch-\d{4}-autobot-full(?:-r2)?)/(0\.h5|file_list\.pkl)',line)
        assert match,line
        digest,root,name=match.groups()
        items.append(dict(relative_path=root+'/'+name,manifest_sha256=digest))
    assert len(items)==40 and len({x['relative_path'] for x in items})==40
    roots=list(dict.fromkeys(x['relative_path'].split('/')[0] for x in items))
    assert len(roots)==20
    result=dict(started_at=datetime.datetime.now().astimezone().isoformat(),expected_total_file_bytes=EXPECTED_TOTAL,base=str(BASE),problems=[],files=[],directories=[],deleted_files=0,deleted_directories=0,read_only=True)
    assert BASE.is_dir() and not BASE.is_symlink() and BASE.resolve()==BASE,'base must be canonical real directory'
    listing=run(['ls','-la','--',str(BASE)])
    if listing['returncode']: result['problems'].append('base ls failed')
    actual=sorted(x.name for x in BASE.iterdir())
    result['base_names_match']=actual==sorted(roots)
    if not result['base_names_match']: result['problems'].append('base directory members differ from manifest roots')
    for root in roots:
        d=BASE/root
        assert d.parent==BASE and d.resolve()==d and not d.is_symlink(),'non-canonical root'
        listing=run(['ls','-la','--',str(d)])
        children=sorted(d.iterdir(),key=lambda x:x.name)
        valid=listing['returncode']==0 and [x.name for x in children]==['0.h5','file_list.pkl'] and all(stat.S_ISREG(x.lstat().st_mode) and not x.is_symlink() for x in children)
        result['directories'].append(dict(path=str(d),only_two_regular_files=valid,directory_stat_bytes=d.lstat().st_size))
        if not valid: result['problems'].append('root contents mismatch: '+str(d))
    if result['problems']:
        result['status']='STOP'; print('PREFLIGHT_JSON',json.dumps(result),flush=True); return 20
    for row in items:
        f=BASE/row['relative_path']; st=f.lstat()
        assert f.resolve()==f and BASE in f.parents and stat.S_ISREG(st.st_mode)
        row.update(path=str(f),bytes=st.st_size,device=st.st_dev,inode=st.st_ino,mtime_ns=st.st_mtime_ns)
        result['files'].append(row)
        print('PLANNED_PATH',json.dumps(dict(path=str(f),bytes=st.st_size)),flush=True)
    total=sum(x['bytes'] for x in result['files'])
    result.update(total_file_bytes=total,total_directory_stat_bytes=sum(x['directory_stat_bytes'] for x in result['directories']),size_matches=total==EXPECTED_TOTAL)
    if not result['size_matches']:
        result['problems'].append('40-file byte sum differs from mandatory CL204 binding')
        result['open_file_check']='NOT_RUN: stopped at size mismatch; no deletion permitted'
        result['df_snapshot']=run(['df','-B1','/mnt/evo'])
        result['status']='STOP'; result['ended_at']=datetime.datetime.now().astimezone().isoformat()
        print('PREFLIGHT_JSON',json.dumps(result),flush=True); return 21
    fuser=shutil.which('fuser')
    if not fuser:
        result['problems'].append('fuser unavailable; cannot verify open-file condition')
    else:
        check=run([fuser,'-v','--']+[x['path'] for x in result['files']])
        result['open_file_check']=check
        if check['returncode']!=1 or check['stdout'].strip() or check['stderr'].strip(): result['problems'].append('fuser indicates a user or incomplete/error check')
    result['df_snapshot']=run(['df','-B1','/mnt/evo'])
    result['status']='STOP' if result['problems'] else 'PASS_READ_ONLY'
    result['ended_at']=datetime.datetime.now().astimezone().isoformat()
    print('PREFLIGHT_JSON',json.dumps(result),flush=True)
    return 22 if result['problems'] else 0

if __name__=='__main__': raise SystemExit(main(sys.argv[1]))
