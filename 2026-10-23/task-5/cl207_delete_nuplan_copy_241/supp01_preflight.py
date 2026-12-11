import base64,datetime,hashlib,json,pathlib,re,shutil,stat,subprocess,sys

BASE=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder')
EXPECTED=481355378818
def now(): return datetime.datetime.now().astimezone().isoformat()
def command(args):
    p=subprocess.run(args,capture_output=True,text=True)
    return dict(args=args,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)
def inspect(encoded):
    data=base64.b64decode(encoded)
    assert hashlib.sha256(data).hexdigest()=='5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db'
    relative=[]
    for line in data.decode().splitlines():
        m=re.fullmatch(r'[0-9a-f]{64}  (train-s02-batch-\d{4}-autobot-full(?:-r2)?/(?:0\.h5|file_list\.pkl))',line)
        assert m,'invalid manifest line'
        relative.append(m.group(1))
    assert len(relative)==len(set(relative))==40
    roots=list(dict.fromkeys(x.split('/')[0] for x in relative))
    assert len(roots)==20
    assert BASE.resolve()==BASE and BASE.is_dir() and not BASE.is_symlink()
    result=dict(started_at=now(),base=str(BASE),expected_file_bytes=EXPECTED,files=[],directories=[],problems=[],deleted_files=0,deleted_directories=0)
    for root in roots:
        d=BASE/root
        assert d.resolve()==d and not d.is_symlink() and d.is_dir() and d.parent==BASE
        s=command(['stat','-c','%s','--',str(d)])
        row=dict(path=str(d),stat_result=s)
        if s['returncode']!=0 or s['stderr'] or s['stdout'].strip()!='4096': result['problems'].append('directory size is not 4096: '+str(d))
        row['bytes']=int(s['stdout'].strip()) if s['returncode']==0 else None
        result['directories'].append(row)
    for rel in relative:
        f=BASE/rel
        assert f.resolve()==f and BASE in f.parents and not f.is_symlink()
        s=f.lstat(); assert stat.S_ISREG(s.st_mode)
        result['files'].append(dict(path=str(f),relative_path=rel,bytes=s.st_size,device=s.st_dev,inode=s.st_ino,mtime_ns=s.st_mtime_ns))
    result['total_file_bytes']=sum(x['bytes'] for x in result['files'])
    if result['total_file_bytes']!=EXPECTED: result['problems'].append('file total mismatch')
    if not result['problems']:
        exe=shutil.which('fuser')
        if exe is None: result['problems'].append('fuser unavailable')
        else:
            check=command([exe,'-v','--']+[x['path'] for x in result['files']])
            result['open_file_check']=check
            if check['returncode']!=1 or check['stdout'].strip() or check['stderr'].strip(): result['problems'].append('fuser found a user or could not conclusively check')
    result['df_before']=command(['df','-B1','/mnt/evo'])
    if result['df_before']['returncode']!=0: result['problems'].append('df failed')
    result['status']='STOP' if result['problems'] else 'PASS'
    result['ended_at']=now()
    print('SUPP01_PREFLIGHT_JSON',json.dumps(result),flush=True)
    return result

if __name__=='__main__':
    result=inspect(sys.argv[1])
    raise SystemExit(20 if result['problems'] else 0)
