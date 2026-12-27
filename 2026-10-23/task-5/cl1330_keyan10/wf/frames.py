import io
from journal import H,need
def unpack(b,first):
    f=io.BytesIO(b)
    parts={}
    expected={'first','public'} if first else {'intent','child','terminal','consume','admin','done','room'}
    while True:
        line=f.readline(256)
        if line==b'WF241 END\n':break
        tag,k,size,sha=line.decode('ascii').rstrip('\n').split(' ')
        need(tag=='WF241' and k in expected and k not in parts and 0<int(size)<=65536)
        raw=f.read(int(size))
        need(H(raw)==sha and len(raw)==int(size))
        parts[k]=raw
    need(set(parts)==expected and not f.read(1))
    return parts
