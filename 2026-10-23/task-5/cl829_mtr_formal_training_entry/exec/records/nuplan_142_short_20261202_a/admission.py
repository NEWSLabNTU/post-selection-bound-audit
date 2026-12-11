from pathlib import Path
import runpy,sys,hashlib
r=Path(__file__).resolve().parent
w=r.parents[3]/'cl471_wayformer_training/remote/ssh142.py'
assert hashlib.sha256(w.read_bytes()).hexdigest()=='03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'
f=runpy.run_path(str(w))['main']
f.__globals__['LOG']=r/'ssh_log'
sys.argv=[str(w),'10.2.15.142','--cmd','nvidia-smi; nvidia-smi -i 1 --query-gpu=index,uuid,name,pci.bus_id,mig.mode.current,memory.used,memory.total,utilization.gpu --format=csv; nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv; df -h /tmp3/thsxw_mtr_formal; ls -ld /tmp3/thsxw_mtr_formal/{artifacts,frozen/nuplan,nuplan_142_inputs}', '--timeout','60']
sys.exit(f())
