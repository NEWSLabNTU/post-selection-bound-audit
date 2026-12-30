"""Only new, deterministic hand cases. The literal count panels are independent of the classifier."""
from history_d1 import Contract, Ref, Window, Menu

CASES = (
    (0,0,'n'), (14,.499,'y'), (15,.5,'n'), (31,4.999,'u'),
    (32,5,'y'), (32,5,'n'), (32,None,'u'), (44,.499,'y'),
    (45,.5,'y'), (64,4.999,'n'), (65,5,'u'), (66,None,'y'),
    (44,0,'u'), (64,None,'n'), (65,.5,'y'),
)

def batch(domain,model):
    refs,windows,menus = [],[],[]
    secs=tuple((i-20)*.1 for i in range(21))
    pose=((0.,0.,0.),)*21
    for i,(n,s,tag) in enumerate(CASES):
        key='synthetic-'+str(i)
        ids=tuple('x'+str(j) for j in range(n))
        dev=('record','day') if domain=='nuPlan_dev' else ()
        refs.append(Ref(key,'ego',ids,*dev))
        windows.append(Window(key,'ego',secs,pose,s,
                       tuple((obj,((j+1.,0.),)*21) for j,obj in enumerate(ids))))
        pair=((ids[0],ids[-1]),) if tag=='y' else () if tag=='n' else None
        menus.append(Menu(key,domain,model,n,ids[:1],ids[-1:],pair))
    return Contract(domain,model,.1,21,tuple(refs)),tuple(windows),tuple(menus)

# A panel has all, eligible, confirmed no, unknown. Digits in a vector denote
# [low, middle, high, missing] (each count in this small example is below ten).
def panel(spec):
    return [list(map(int,word)) for word in spec.split()]

TOTAL=panel("4533 2211 1211 1111")
COARSE=[
    panel("2000 1000 1000 0000"),
    panel("0200 0000 0100 0100"),
    panel("2333 1211 0111 1011"),
]
FINE=[
    ['32-44',panel("2021 1010 0010 1001")],
    ['45-64',panel("0201 0100 0101 0000")],
    ['65+',panel("0111 0101 0000 0010")],
]
ACTUAL=[
    [0, panel("1000 0000 1000 0000")],
    [14,panel("1000 1000 0000 0000")],
    [15,panel("0100 0000 0100 0000")],
    [31,panel("0100 0000 0000 0100")],
    [32,panel("0021 0010 0010 0001")],
    [44,panel("2000 1000 0000 1000")],
    [45,panel("0100 0100 0000 0000")],
    [64,panel("0101 0000 0101 0000")],
    [65,panel("0110 0100 0000 0010")],
    [66,panel("0001 0001 0000 0000")],
]
