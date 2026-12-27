import os,sys,runpy,json
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
os.environ["CUDA_VISIBLE_DEVICES"]=""
import reader_r2 as reader
sys.modules["reader"]=reader
from pathlib import Path
test=Path(__file__).with_name("check_pc.py")
assert reader.sha(test.read_bytes())=="6f5c90da03a726eaa3d5a952e486b9ad653c60cb2967ddcb8ca4506fb280dcb1"
runpy.run_path(str(test),run_name="__main__")
for case in ("missing","zero"):
    def read(folder):
        return json.loads((reader.ROOT/"records"/folder/case/"main.json").read_bytes())
    old,new=read("try1"),read(sys.argv[1])
    count=0
    for row in new["scenes"]:
        arm=row["F0-29"]
        key=arm.pop("S_action")
        abstain=arm.pop("S_abstain")
        assert abstain==(key is None)
        if not abstain:
            assert key[0]=="R" and key in row["actions"]
            count+=1
    print("E3",case,"main S selected",count,"checked rows",len(new["scenes"]),"expected",21)
    print("E3",case,"all prior fields unchanged observed",new==old,"expected True")
    assert old==new
print("R2 RESULT: PASS")
