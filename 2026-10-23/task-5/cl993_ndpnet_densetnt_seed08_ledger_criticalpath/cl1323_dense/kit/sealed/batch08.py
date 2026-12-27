"""08 batch fallback only. No I/O. Call inside the original authenticated planner.
Partition the same 5,858 entries before production. One active batch for both cards.
No staging release or fallback authorization is conferred by this plan.
"""
from hashlib import sha256
from json import dumps

RAW = 5845
BLOCK = 4096
LOCAL = 3_000_000_000
SEALED = 3_100_000_000
LEAVE = 15_000_000_000
EXTRA = 512_000_000
COUNT = 3_299_254
UUID = ('GPU-24d17003-cd42-7adc-fa80-2da689e6f151','GPU-911e7491-9515-5b40-860a-2a3e24c60be8')

def need(x):
    if not x:
        raise ValueError('hold before writing')

def ranges(layout):
    """Input from b12.layout. Emit [first,stop) and exact raw/rounded byte counts."""
    result = []
    first = cursor = used = raw = 0
    totals = [0,0]
    need(len(layout)==5858)
    for index,(i,_,offset,n,device) in enumerate(layout):
        need(all(type(x) is int for x in (i,offset,n)))
        need(index==i and cursor==offset and n>0 and device in UUID)
        size = ((n*RAW+BLOCK-1)//BLOCK)*BLOCK
        need(size<=LOCAL)
        if used+size>LOCAL:
            result.append((first,index,raw,used))
            first,raw,used=index,0,0
        cursor+=n
        totals[UUID.index(device)]+=n
        used+=size
        raw+=n*RAW
    result.append((first,len(layout),raw,used))
    need(cursor==COUNT and totals==[1649627,1649627])
    need(sum(z[3] for z in result)==19296333824)
    blob=dumps([20261008,result],separators=(',',':')).encode('ascii')
    return tuple(result),sha256(blob).hexdigest()

def preflight(remaining, local_free, nas_free, local_other, nas_other, temporary, nas_aux):
    """Lower bounds only. Both frees net of quota. Site adds actual load, peak, journals and NAS headroom.
    Locations, deadlines, unspent status, inode, crypto and supervised release stay external.
    """
    need(all(type(x) is int and x>=0 for x in (local_free,nas_free,local_other,nas_other,temporary,nas_aux)))
    need(remaining and temporary>=EXTRA and nas_aux>0)
    need(all(0<r[2]<=r[3]<=LOCAL for r in remaining))
    need(local_free>=LEAVE+temporary+local_other+LOCAL+SEALED)
    need(nas_free>=nas_other+nas_aux+len(remaining)*SEALED)
