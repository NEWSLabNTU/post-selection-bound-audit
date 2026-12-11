import sys,subprocess,shlex,pathlib,time
sys.stdout.reconfigure(encoding='utf-8')
L=pathlib.Path(__file__).absolute().parents[1]
TARGET='root@connect.bjb1.seetacloud.com';HOST='autodl-container-cf62499659-e84c6e05'
sshargs=['ssh','-p','48329','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=3',TARGET]
def ssh(cmd,data=None):
 cmd='test "$(hostname)" = '+shlex.quote(HOST)+' || exit 91\n'+cmd
 r=subprocess.run(sshargs+[cmd],input=data,capture_output=True)
 (L/'logs'/('command_'+str(time.time_ns())+'.txt')).write_bytes(r.stdout+b'\nSTDERR\n'+r.stderr)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')+r.stdout.decode(errors='replace'))
 return r.stdout
if __name__=='__main__':
 action,*args=sys.argv[1:]
 if action=='exec':print(ssh(args[0]).decode(errors='replace'))
 elif action=='script':
  cmd='env PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=20261013 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 /root/miniconda3/envs/autobot_v1/bin/python -B - '+' '.join(shlex.quote(x) for x in args[1:])
  print(ssh(cmd,pathlib.Path(args[0]).read_bytes()).decode(errors='replace'))
 elif action in ['push','pull']:
  ssh('true')
  opts=['scp','-P','48329','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-p']
  subprocess.run(opts+([TARGET+':'+args[0],args[1]] if action=='pull' else [args[0],TARGET+':'+args[1]]),check=True)
