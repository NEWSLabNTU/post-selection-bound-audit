from pathlib import Path
from hashlib import sha256
items=[["cl_mainline_private_20261226\\cl_dg_1227\\supp04_r4_sim_20261229.py","4d8cce658b4d5db4a4eba56de104453c451d43626cac0180aa3793aaa915d8fd"],["cl_mainline_private_20261226\\cl_dg_1227\\supp04_r4_check_20261229.txt","7a8650830ea62cdbb5a057787f53d4138f6cacdead8728beaa1ecea5dcdcfb84"]]
for file,exp in items:
    got=sha256(Path(file).read_bytes()).hexdigest()
    print(file,'expected',exp,'observed',got)
    assert exp==got
print('PASS')