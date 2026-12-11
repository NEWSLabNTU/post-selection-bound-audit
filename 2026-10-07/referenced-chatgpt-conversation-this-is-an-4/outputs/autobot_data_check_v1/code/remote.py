import sys,subprocess,shlex, pathlib,json,time
sys.stdout.reconfigure(encoding='utf-8')
ROOT=pathlib.Path(__file__).resolve().parents[1]
HOST={'52950':'connect.bjb2.seetacloud.com','48329':'connect.bjb1.seetacloud.com'}
def ssh(host, command, data=None):
    args=['ssh','-p',host,'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ConnectionAttempts=2','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=3',f'root@{HOST[host]}',command]
    r=subprocess.run(args,input=data,capture_output=True)
    (ROOT/'logs'/f'command_{host}_{time.time_ns()}.txt').write_bytes(r.stdout+b'\nSTDERR\n'+r.stderr)
    if r.returncode: raise RuntimeError(r.stderr.decode(errors='replace')+r.stdout.decode(errors='replace'))
    return r.stdout
def scp(host,src,dest,pull=False):
    remote=f'root@{HOST[host]}:'
    args=['scp','-P',host,'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ConnectionAttempts=2','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=3','-p']
    args.extend([remote+src,dest] if pull else [src,remote+dest])
    subprocess.run(args,check=True)
if __name__=='__main__':
    action,host,*a=sys.argv[1:]
    if action=='exec': print(ssh(host,a[0]).decode(errors='replace'))
    elif action=='script': print(ssh(host,'env PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=20261013 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 /root/miniconda3/envs/autobot_v1/bin/python -B - '+ ' '.join(shlex.quote(x) for x in a[1:]),pathlib.Path(a[0]).read_bytes()).decode(errors='replace'))
    elif action=='push': scp(host,a[0],a[1])
    elif action=='pull': scp(host,a[0],a[1],True)
