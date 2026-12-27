from pathlib import Path
O=Path(__file__).parent
d=O.parent/'cl1330_keyan10/ndp/s5_staged/code'
for path,ls in [(O/'ndp_s5_cost_model01.py',[18,19,20,21,22,23,24,25,26,33]),(d/'parent.py',[10,89]),(d/'first_bucket.py',[13,14])]:
    xs=path.read_text(encoding='utf-8').splitlines()
    for i in ls:print(path.name,i,xs[i-1])
