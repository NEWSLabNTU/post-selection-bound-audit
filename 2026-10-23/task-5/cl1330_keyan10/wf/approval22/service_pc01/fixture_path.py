from pathlib import Path
P=Path(__file__).resolve().parent
fixture=P.parents[3]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/a13_pc/fixture13_r2.py'
for path,nums in [(P/'check_hooks.py',[25,26,27,29]),(fixture,[7,8,9])]:
    rows=path.read_text('utf8').splitlines()
    for i in nums:print(path.name,i,rows[i-1])
for value in [P/'fixture13.py',fixture]:
    print(value,'parents of parent',len(value.parent.parents))
