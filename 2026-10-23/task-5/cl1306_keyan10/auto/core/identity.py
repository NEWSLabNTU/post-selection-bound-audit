"""Offline candidate for authorized custody only. No files, model, credentials or shell entry."""
import csv,io,hashlib,re
def require(x):
    if not x:raise ValueError('controlled binding failure')
ATTR='c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430'
def independent_roster(raw,cache_rows,common_rows):
    # These three objects come from separately authenticated sources, never from worker output.
    require(len(raw)==495319 and hashlib.sha256(raw).hexdigest()==ATTR)
    r=csv.DictReader(io.StringIO(raw.decode('utf8'),newline=''))
    keys=('window_id','recording_id','vehicle_day','city')
    require(len(r.fieldnames)==4 and set(r.fieldnames)==set(keys))
    rows=[]
    for x in r:
        require(set(x)==set(keys) and all(x[k] and x[k]!='UNRESOLVED' for k in keys))
        rows.append(tuple(x[k] for k in keys))
    rows.sort(key=lambda y:y[0].encode('utf8'))
    require(len(rows)==len(set(x[0] for x in rows))==4817)
    require(len(set(x[1:3] for x in rows))==len(set(x[1] for x in rows))==len(set(x[2] for x in rows))==243)
    ref=[x[:3] for x in rows]
    require(ref==list(cache_rows) and rows==list(common_rows))
    return tuple(ref)
class DigestList:
    # Preflight stores only the two binary digest arrays. __getitem__ keeps pair.py exact.
    def __init__(self,values,n):
        require(len(values)==n and all(re.fullmatch('[0-9a-f]{64}',x) for x in values))
        self.raw=bytes.fromhex(''.join(values))
        require(len(self.raw)==32*n)
    def __len__(self):return len(self.raw)//32
    def __getitem__(self,i):
        if i<0 or i>=len(self):raise IndexError
        return self.raw[i*32:(i+1)*32].hex()
def compact_side(checked):
    # Only from a previously authenticated shard. No repacking of stored bytes.
    y=dict(checked)
    for k in ('tensor_sha256','post_ids_sha256'):
        y[k]=DigestList(checked[k],checked['n_actions'])
    return y
def bind(grant,expected,peer,claims,verifier):
    # require a verifier anchored outside the execution account
    require(verifier.validate_owner_and_once(grant,expected) is True)
    require(verifier.confirm_os_peer(peer,expected) is True)
    require(verifier.validate_projection_rights(grant,claims) is True)
    return verifier.pin_one_channel(grant,peer,expected)
