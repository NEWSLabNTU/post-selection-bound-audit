nvidia-smi
set -eu
export PYTHONDONTWRITEBYTECODE=1
python3 -B - 'ODBiODMxMDFlM2I1NWY1NDdhOWJmYTQ3NTBmYzUzYjlmZGExZDlkZTZlNzI1ZDlhMGE1ODQ1YmI5MWFmYTdkNiAgdHJhaW4tczAyLWJhdGNoLTAwMDEtYXV0b2JvdC1mdWxsLzAuaDUKYWZkNDhkN2M3ODNkOWYxMTExYmI1M2I1NjgxYTI2MjdjNzQ4NzgwN2VjNGY4NGE2NjVhNjEyY2E5NWJiOTg2MSAgdHJhaW4tczAyLWJhdGNoLTAwMDEtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKNzJkMzJlYzc1ZDVjNTUxOTMzYWU1YjY2MGFhMmFmMGFiNDFhMjVkMWFjMDY1ZDY0Yjc4NWM2YWJkM2JkMzdhZSAgdHJhaW4tczAyLWJhdGNoLTAwMDItYXV0b2JvdC1mdWxsLzAuaDUKYWUzYWMwOTgxNGZhMzc5NTU0MjI5YTQyY2FlMmQxZDE1NjVjYzYyODc0Zjc0ZWMzZmI1OTQ0YTE2MDE1MGY5NSAgdHJhaW4tczAyLWJhdGNoLTAwMDItYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKMmY0MjYyMzJkYjBhN2M3NDcyNWVkNDBkNjY0ZjQwZThhMTE5N2M1NDZjZGY4M2QyNzFhNDUxZGMxNzMxODVkNSAgdHJhaW4tczAyLWJhdGNoLTAwMDMtYXV0b2JvdC1mdWxsLXIyLzAuaDUKNDE3YTA5MTJhNmZhNTgxZGRkZDY4NDk3YTQ0OTBhYmI5ODNkZGM3ZDliZGY5OGUwYjZlNzM4YzFhMDM2MWY4ZSAgdHJhaW4tczAyLWJhdGNoLTAwMDMtYXV0b2JvdC1mdWxsLXIyL2ZpbGVfbGlzdC5wa2wKMDEyZGVhMDk0YWNhMzM4YTA1MWMwMDMxMDIzYzRlOWY4OTU1Njc0ZmExMTc0NTYxNzUwOTVkNTIzYWM4ZTM0ZSAgdHJhaW4tczAyLWJhdGNoLTAwMDQtYXV0b2JvdC1mdWxsLzAuaDUKMzJmMmE1YzJmMWVjM2U3NTBhZWVkMTM3ODYxNjAzNGNjNGI0OWRhOWYzNDk1Zjk5ZGU1OGNmYWEzNzQyZDU0ZCAgdHJhaW4tczAyLWJhdGNoLTAwMDQtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKYWRlNzhlY2U0MDliOWNjNTcxZmQzZjc2MDBkMzBkNDY0N2NkOGE2MjM1MTk5MTQ1ZjcwOWQzOTRhMTg0ODY0MyAgdHJhaW4tczAyLWJhdGNoLTAwMDUtYXV0b2JvdC1mdWxsLzAuaDUKNGI0MTFiOTM5MDZkMTAxZjA5N2RmMjdmNzc4MGExYTljZjhhY2FlMzVmMzhiZTRlODM3ZjUyNTY2ZWViM2E1OCAgdHJhaW4tczAyLWJhdGNoLTAwMDUtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKY2NmZTlkNDE5MTUyYWRhMTc1OWU4N2Y1ZjZlYmExMjkyMDIxNzExZDgwNjAyN2FjNzRmOGFkZDhlYmQzNTQ2OCAgdHJhaW4tczAyLWJhdGNoLTAwMDYtYXV0b2JvdC1mdWxsLXIyLzAuaDUKZDMyMmM1NWY3YTA5NjQxYzk2MTE0YjUwZGM3NzI4YjE3NjQ1ODQ2Y2RjYzUxNmI0ZGVmMGY4NDJlYzUxZTk4MCAgdHJhaW4tczAyLWJhdGNoLTAwMDYtYXV0b2JvdC1mdWxsLXIyL2ZpbGVfbGlzdC5wa2wKYzZjYjkyZDRlZGI4YzY5ZWQ3YmM4MmU0OWU1YTg1OTEyOTZiNWZlZTM4NDkxNWEyOTFhNGQ4NjMyYTdlMTNhZiAgdHJhaW4tczAyLWJhdGNoLTAwMDctYXV0b2JvdC1mdWxsLzAuaDUKZGU1MmE5Yzc4Y2NjZGY5NDNiZWNhY2M1MGRlZWEwZWQwOGJiY2Q4YWZkYWEyN2I3MjVlYmY0MzcyNjFlMjc3MCAgdHJhaW4tczAyLWJhdGNoLTAwMDctYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKMjgzNWQ0NDY5OWJlMDBhNmEyMjQzYjk0OTJjMjhjN2MzNjRmNThkMzY5OWQxYjZlYWVmZDNiZTQ0ZDk2OWYyMiAgdHJhaW4tczAyLWJhdGNoLTAwMDgtYXV0b2JvdC1mdWxsLzAuaDUKODQ0YjNjODg5MmE5ZWY5NzVkZjRlZDY4NzgyMmRmZWY0YWZkYmZjYTgwYjZhZDE0NTg3OWE5YTMwMGM0NWFhMyAgdHJhaW4tczAyLWJhdGNoLTAwMDgtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKMjg1Nzc5ZTZlNjk1Y2YzMGZlZTA0YjEwMjhlY2UwZGQ2MDYyMTI5OTA0NDE0ODM3YzliNzIxZjY1ZTNmZDc1ZSAgdHJhaW4tczAyLWJhdGNoLTAwMDktYXV0b2JvdC1mdWxsLzAuaDUKMmY0NDA4ZTY2NjIxMjA1MWRkZmJhYWFjYmY0MGUzNGFlMWY1MTQ4N2FhNGU3NzFlMjIxYjE4ZDY5OGQ1ZGYxZiAgdHJhaW4tczAyLWJhdGNoLTAwMDktYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKZjJmYzIxNGQyMjY4YzA1NjUxMTJkNGI3MmI2ZmQxZTliOTMwZGE2NDg0ZGM1ZTFiZjM2ZGUyNmI3Y2I2MjEyOSAgdHJhaW4tczAyLWJhdGNoLTAwMTAtYXV0b2JvdC1mdWxsLzAuaDUKMmI3M2ZkNDY2YjE0ODUzNDcwOGE2YTdjM2Y2Zjg0MDdlYjg2ZDFhNmZkN2I0NGQyOWI5ZGU1MDJiN2I2NDc4NSAgdHJhaW4tczAyLWJhdGNoLTAwMTAtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKMWUxYjAwNzE1ZDcwNjVkZGY4YTQ4N2M1MWViODY5OTgxYzE5ODgxYTdiNDVmZGViZWY2MjE4NWY1MmM5NGMzMSAgdHJhaW4tczAyLWJhdGNoLTAwMTEtYXV0b2JvdC1mdWxsLzAuaDUKMWQ4NDk5ODQ3YTQwZTdjYTdlOTM2N2E5YzRkMzJmNGQ1ZWFkN2Y2ZWUyMzRhNjFmNDQ0MWQxNTg2NTlkZmE5NyAgdHJhaW4tczAyLWJhdGNoLTAwMTEtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKOTA4MmU5MTBhYWY4ZTc2NjcxOTdmZjY4OGM1MDQyODgzZTA3NDFlOWYyMTMxZGRjMTM4YzNlMDE5NzJiY2M0NiAgdHJhaW4tczAyLWJhdGNoLTAwMTItYXV0b2JvdC1mdWxsLzAuaDUKYjUyYWU1Zjg3YzRkM2M2ZTkyMmMzZGFlNzc4YmMwMjNlNTQ3ZWNiMDQwYmQ1YmQ3MDczZjZhNmU1MGE4ZjMxYyAgdHJhaW4tczAyLWJhdGNoLTAwMTItYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKZDRiNTNmOTJlOTdjYTlhMzA0ZDJkODJlY2Q3YzI4ODNkY2Q0Yzk3ZTY3MzM0MmE1OTkwODAxZmUwNmFhOThjZCAgdHJhaW4tczAyLWJhdGNoLTAwMTMtYXV0b2JvdC1mdWxsLzAuaDUKODk5NDM3NjJiMjg1Y2Q0OGU3YTVkZmEwMTM0YjUwZTRkZDkwZGVhMzhiN2E4ZTMzZmJmZjAwYmZlNzk0NDNlOCAgdHJhaW4tczAyLWJhdGNoLTAwMTMtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKMmMxYjMwMTA4ZDExNDdmMjI1Njk0YjczNjNjNjIwOWZjZWQyZmVmZWVmNzJlZjMyOGY4YTY2MWM0ODFjMmE0OSAgdHJhaW4tczAyLWJhdGNoLTAwMTQtYXV0b2JvdC1mdWxsLzAuaDUKYTFjOWQ4M2M4ZGY2YjhiOTdlY2M1MGFlZWJkODg4MDM2Y2RiOTVlNTZlODhhNDRmYzIwZWRiMWYwY2U1MGJjYiAgdHJhaW4tczAyLWJhdGNoLTAwMTQtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKN2EzMjFhOWIyODNkMWQ5MDhlZTJkOTc1OGY2MGM0MDBlOTU1NDhkZTk5NDAzM2ZlNDViMDE3MTQzYmQxNmJiYyAgdHJhaW4tczAyLWJhdGNoLTAwMTUtYXV0b2JvdC1mdWxsLzAuaDUKNjU4NGE5YjA1NmZjZDk4NWFkMGQxNDRkODBhMDkyZDI4MTYxMmFiNDNjMzUyYmYzYTgzZDViY2Q2MjhiNDRjYyAgdHJhaW4tczAyLWJhdGNoLTAwMTUtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKMDJjMDliMmUyNWRhNjQyNDVkOTZlYWI3YmZhMzg3ZDYwM2Y2OGVhYWMxYjhhMTMyYTlhZWI3M2Q4Njk2ZWQxZSAgdHJhaW4tczAyLWJhdGNoLTAwMTYtYXV0b2JvdC1mdWxsLzAuaDUKZmIzYjM1ZWM3MDE1MmYwNGM1Zjc4OGJkODBkYzQ5OWYxODlmMzJmN2RmMjdmMjU1NmEyMjc0NTBmOTNkMDk5NCAgdHJhaW4tczAyLWJhdGNoLTAwMTYtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKYzFlMGZhY2U4MDc3OTIzYzQ4MjI0ODM3YmIyOTY4MTQ5OTU5NzJjMTQ2OTgyMTYyNjk3YjRhOGQ0OWVlN2IxMyAgdHJhaW4tczAyLWJhdGNoLTAwMTctYXV0b2JvdC1mdWxsLzAuaDUKMWY2YTNjYzU1Y2M0MmQ3OTNlOGEwMDVkZWUwMzEyMThlNTViZTlmNDA4Mjg3OTNlN2FiMDMzZmI4ZTkyMmQ3YyAgdHJhaW4tczAyLWJhdGNoLTAwMTctYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKNmFjYWM2ZWJiNmYyZjA3NDA2MTM3N2VmMmYxZTZmM2EwYzk5NzY5MTE3NWMzYmM1MTYxZTVjZWE4Y2NmOTFjMCAgdHJhaW4tczAyLWJhdGNoLTAwMTgtYXV0b2JvdC1mdWxsLzAuaDUKNTQ4ZmNhNDc5NTZkOTkyOGJjNTBhNTc3MjgzYjdjMzQ0ZDYzZTJjYzM4YTc1YTE2NGQ1M2FhMWFhYTk4MTQ2OSAgdHJhaW4tczAyLWJhdGNoLTAwMTgtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKOThkZjhlZGQxYTQzZTNjZmU5MTlmMWIxZmY1OTlmMjA3YjA4ZGYzOTE4MzdkOGZjMzAyY2M0MDcxZmRlM2Y1MCAgdHJhaW4tczAyLWJhdGNoLTAwMTktYXV0b2JvdC1mdWxsLzAuaDUKZDAyNTMyZWE1ZjBjNGZiZGY0NWUyYTQ4NDVlMzMxMDQ5NjljY2UyYTQ5MWJlMGM0MmJlODQxYzNhODM4YWJlOCAgdHJhaW4tczAyLWJhdGNoLTAwMTktYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wKNDA5NjQyM2JhYmEzYWJhNGUzMzhiYmVmYWUwNzI5OTE3MWYwMGRlZWI2MzQ3Zjc5OGE0MzAzZGFkYTVlZjU0NCAgdHJhaW4tczAyLWJhdGNoLTAwMjAtYXV0b2JvdC1mdWxsLzAuaDUKMDM2OTllZjRhOGM1M2Y3ZDJmZDQ1NzUyMDhkMjM0NzYwMGNkNmE1NDcwN2YxZjA4ZTJjN2YzYjUyNTJjMGY1MiAgdHJhaW4tczAyLWJhdGNoLTAwMjAtYXV0b2JvdC1mdWxsL2ZpbGVfbGlzdC5wa2wK' <<'CL207PY'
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

CL207PY
