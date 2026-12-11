from pathlib import Path
import base64,json,shlex,subprocess,sys,zlib
C=Path(__file__).resolve().parent
I=json.loads((C/'REHEARSAL_IDENTITY.json').read_bytes())
CFG=json.loads((Path(I['task_root'])/'amendment04/config.json').read_bytes())
def execute(label, script, audited=False, timeout=60):
    encoded=base64.b64encode(zlib.compress(script.encode())).decode()
    code="import base64,zlib;exec(compile(zlib.decompress(base64.b64decode("+repr(encoded)+")),'<rehearsal-check>','exec'))"
    ssh=CFG['desktop']['ssh'] if audited else r'C:\Windows\System32\OpenSSH\ssh.exe'
    argv=[ssh,'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=20',CFG['desktop']['target']]
    if not audited:argv.insert(1,'-n')
    command=shlex.join(([CFG['launch']['python'],'-B','-c',code]) if audited else ['ionice','-c','2','-n','7','nice','-n','19','env','OPENBLAS_NUM_THREADS=1','OMP_NUM_THREADS=1','MKL_NUM_THREADS=1',CFG['launch']['python'],'-B','-c',code])
    folder=C/'remote_checks';folder.mkdir(exist_ok=True)
    try:r=subprocess.run(argv+[command],capture_output=True,timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        (folder/(label+'.stdout.txt')).write_bytes(exc.stdout or b'')
        (folder/(label+'.stderr.txt')).write_bytes(exc.stderr or b'')
        (folder/(label+'.json')).write_text(json.dumps(dict(timeout=timeout,argv=argv+[command]),indent=2)+'\n',encoding='utf-8')
        raise RuntimeError('SSH timeout; evidence saved as '+label) from None
    (folder/(label+'.stdout.txt')).write_bytes(r.stdout)
    (folder/(label+'.stderr.txt')).write_bytes(r.stderr)
    (folder/(label+'.json')).write_text(json.dumps(dict(rc=r.returncode,argv=argv+[command]),indent=2)+'\n',encoding='utf-8')
    if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-4000:])
    return r.stdout.decode()
if __name__=='__main__':
    print(execute(sys.argv[1],Path(sys.argv[2]).read_text(encoding='utf-8'), '--audit' in sys.argv))
