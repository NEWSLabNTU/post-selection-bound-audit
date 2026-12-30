from pathlib import Path
D=Path(__file__).resolve().parent
z=(D/'records/zero4.txt').read_text(encoding='utf8').splitlines()
def original(i):
    s,=[l for l in z if l.startswith('C%d | sha | '%i)]
    return D.parents[14]/s.split(' | ')[2][3:]
for p,lo,hi in [(D/'check4_bill.py',64,76),(original(7310),13,20),(original(1575),16,22)]:
    for i,x in enumerate(p.read_text(encoding='utf8').splitlines(),1):
        if lo<=i<=hi:print(p.name,i,x)
print((D/'records/check4_bill.txt').read_text(encoding='utf8').splitlines()[-1])
