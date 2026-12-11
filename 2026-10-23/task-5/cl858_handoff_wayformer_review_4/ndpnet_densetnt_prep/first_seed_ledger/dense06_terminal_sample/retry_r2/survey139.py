import subprocess
from pathlib import Path
root=Path(__file__).parent
script=r'''date -Is
hostname
id
nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
findmnt -rn -o SOURCE,TARGET,FSTYPE | grep -E ' /$| / |/home|/mnt|sshfs|nfs'
df -B1 / /home/thsxw
for p in /mnt/p5plus /mnt/p5plus/thsxw /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203; do
 if test -e "$p"; then stat -c '%n %U %G %a' "$p"; df -B1 "$p"; else printf 'ABSENT %s\n' "$p"; fi
done
command -v python3
python3 -B -c 'import sys,importlib.util; print(sys.version); print("torch",importlib.util.find_spec("torch"))'
'''
cmd=['ssh','-F','none','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=8','-i',str(Path.home()/'.ssh/id_ed25519'),'thsxw@10.4.42.139','bash --noprofile --norc -s']
with (root/'survey139.txt').open('xb') as f:
 r=subprocess.run(cmd,input=script.encode(),stdout=f,stderr=subprocess.STDOUT)
print('exit',r.returncode)
