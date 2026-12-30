"""Pure in-domain projection. No archive, path or data opens, no issuance."""
from pathlib import PurePosixPath
from hashlib import sha256
import json

LIMIT=32*1024*1024

def need(v):
    if not v:raise ValueError('projection')

def encode(x):
    # Original cursor.wire, including ASCII escaping and trailing LF.
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

def payload(records):
    """Only the original verified cursor tuple, before admission in the original holder."""
    need(type(records) is tuple and len(records)==5867)
    return encode([[r.i,r.sid,r.ego,str(r.path),r.digest,r.excluded] for r in records])

def match(raw,root,expected=None):
    need(type(raw) is bytes and 0<len(raw)<=LIMIT)
    rows=json.loads(raw)
    need(type(rows) is list and encode(rows)==raw)
    root=PurePosixPath(root)
    ids=set(); paths=set(); order=sha256(); live=[]
    need(root.is_absolute() and '..' not in root.parts)
    if expected is not None:need(len(rows)==len(expected))
    for j,row in enumerate(rows):
        need(type(row) is list and len(row)==6)
        i,sid,ego,path,digest,out=row
        need(type(i) is int and i==j and type(out) is bool)
        need(all(type(s) is str and s and '\0' not in s for s in (sid,ego,path,digest)))
        p=PurePosixPath(path)
        need(str(p)==path and p.parent.parent==root and p.suffix=='.pkl' and '..' not in p.parts)
        need(sid not in ids and p not in paths)
        need(len(digest)==64 and set(digest)<=set('0123456789abcdef') and len(set(digest))>1)
        if expected is not None:need((i,sid,ego,out)==expected[j])
        order.update(encode([i,sid,ego,out,digest]))
        ids.add(sid); paths.add(p)
        if not out:live.append((path,digest))
    need(len(rows)==5867 and len(live)==5858)
    return live,order.hexdigest()

def bind(raw,root,original,expected=None):
    need(type(raw) is bytes and 0<len(raw)<=LIMIT)
    paths,ordering=match(raw,root,expected)
    need(len(paths)==5858)
    return paths,dict(release=original,projection=sha256(raw).hexdigest(),order=ordering)
