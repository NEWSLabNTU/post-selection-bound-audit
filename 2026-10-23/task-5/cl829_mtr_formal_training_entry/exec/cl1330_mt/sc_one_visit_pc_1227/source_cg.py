"""Independent reader of one named column. No access to the primary decoder or arm map."""
import json,hashlib,struct
def source_cg(raw,seal,seed,version,index,formal,n,consumed):
    def demand(x):
        if not x:raise ValueError('source-CG')
    def pairs(seq):
        obj={}
        for key,value in seq:
            demand(key not in obj)
            obj[key]=value
        return obj
    demand(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==seal)
    start=raw.index(b'\n')+1
    h=json.loads(memoryview(raw)[:start].tobytes().decode('utf8'),object_pairs_hook=pairs)
    demand(h['version']==1 and h['seed']==seed and h['arm']==version and h['index']==index
           and h['source']==formal and h['unit']=='mm' and h['gate']['pass'] is True)
    cursor=start
    found=None
    names=set()
    for label,dims in h['arrays']:
        demand(type(label) is str and label not in names and type(dims) is list)
        names.add(label)
        length=8
        for size in dims:
            demand(type(size) is int and size>=0)
            length*=size
        demand(cursor+length<=len(raw))
        if label=='CG|F0':
            demand(found is None and dims==[n] and length==n*8)
            found=(cursor,length)
        cursor+=length
    demand(cursor==len(raw) and found is not None and len(consumed)==n*8)
    pos,length=found
    for offset in range(0,length,8):
        demand(struct.unpack_from('<Q',raw,pos+offset)==struct.unpack_from('<Q',consumed,offset))
    return pos,length,hashlib.sha256(consumed).hexdigest()
