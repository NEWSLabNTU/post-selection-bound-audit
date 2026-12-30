from pathlib import Path
import importlib.util
base=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('r',base/'render.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
raw=r.compile_pair(str(r.ROOT/'launch_ab_29j.sh'),'e0cb910991d95236b34176cf4bea33e6532f1373263e0d20eae58af7ebb0b7bf','d'*64,'LOCAL_SIM_1')['status.sh']
for i,line in enumerate(raw.splitlines(),1):
    if any(p in line for p in (b'Popen',b'save(',b".open('xb')",b'os.link(')):
        print(i,line)
