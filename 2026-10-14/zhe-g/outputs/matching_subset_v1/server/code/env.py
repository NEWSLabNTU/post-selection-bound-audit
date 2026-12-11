import os,sys,subprocess,datetime
from pathlib import Path
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
print(datetime.datetime.utcnow().isoformat()+'Z',flush=True)
for cmd in [['nvidia-smi'],['df','-h','/root/autodl-tmp'],['free','-m']]:
    p=subprocess.Popen(cmd)
    with (root/'pids.txt').open('a') as f: f.write(datetime.datetime.utcnow().isoformat()+'Z ENV_CHILD pid='+str(p.pid)+' command='+repr(cmd)+'\n')
    rc=p.wait()
    with (root/'pids.txt').open('a') as f: f.write(datetime.datetime.utcnow().isoformat()+'Z ENV_CHILD_END pid='+str(p.pid)+' exit='+str(rc)+'\n')
    # nvidia-smi may be unavailable in cardless mode, which is not a CPU failure.
    if rc and cmd[0]!='nvidia-smi': raise SystemExit(rc)
for name in ['memory.max','cpu.max']:
    p=Path('/sys/fs/cgroup')/name
    if p.exists(): print(str(p),p.read_text().strip())
