"""Print the arithmetic inputs and first diagnostic only, no import of either target."""
from pathlib import Path
D=Path(__file__).resolve().parent
for name,lo,hi in [('verify_room.py',13,21),('startup_room.py',9,27),('records/room_pc.post',3,5)]:
    rows=(D/name).read_text('utf-8').splitlines()
    for n,t in enumerate(rows,1):
        if lo<=n<=hi:print(name,n,t)
M=1048576
b=4096
print('MiB, block:',M,b)
print('offer = 9 MiB + 1 block:',9*M+b)
print('example input = 10 MiB + 2 blocks:',10*M+2*b)
print('CONTROL, once, start at file ceiling rounded:',b,b,M)
print('offer + CONTROL + once + start:',9*M+b+b+b+M)
print('example input minus those four terms:',10*M+2*b-(9*M+b)-b-b-M)
print('inodes before worker: offer, CONTROL, once, start:',10,1,1,1)
