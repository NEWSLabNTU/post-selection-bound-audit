"""One authenticated release buffer. No decoding of annotations or unrelated values."""
import hashlib,json,os,re,stat
from pathlib import Path,PurePosixPath

LIMIT=32*1024*1024
N=5867
FIELDS=frozenset((b'scenario_id',b'sdc_id',b'path',b'sha256'))
TOKEN=re.compile(rb'"locators"\s*:\s*\{')
STRING=re.compile(rb'"(?:[^"\\\x00-\x1f]|\\.)*"')
NAME=re.compile(rb'"([a-zA-Z_][a-zA-Z_0-9]*)"')
NUMBER=re.compile(rb'-?(?:0|[1-9][0-9]*)')
GAP=re.compile(rb'[ \r\t\n]*')
def need(ok):
    if not ok:raise ValueError('location')
def digest(b):return hashlib.sha256(b).hexdigest()

# The release writer spreads an original row. Ignore extensions as opaque bytes.
def _skip(raw,pos):
    level=0
    while pos<len(raw):
        c=raw[pos]
        if c==34:
            m=STRING.match(raw,pos)
            need(m is not None)
            pos=m.end()
            continue
        if c in (91,123):level+=1
        if c in (93,125):
            if level==0:return pos
            level-=1
        if c==44 and level==0:return pos
        pos+=1
    raise ValueError('invalid member')

def project(raw,pin):
    # Original fixed release digest authenticates the entire JSON, including its format.
    # Match the same unique locator token as cursor.registry, without decoding the document.
    need(type(raw) is bytes and digest(raw)==pin)
    token,=TOKEN.finditer(raw)
    pos=token.end()
    def peek():
        nonlocal pos
        pos=GAP.match(raw,pos).end()
        return raw[pos:pos+1]
    def eat(char):
        nonlocal pos
        need(peek()==char)
        pos+=1
    def scalar(integer=False):
        nonlocal pos
        tag=peek()
        need(tag==b'"' or integer)
        m=(STRING if tag==b'"' else NUMBER).match(raw,pos)
        need(m is not None)
        pos=m.end()
        return json.loads(m[0])
    rows=[]
    while peek()!=b'}':
        if rows:eat(b',')
        k=scalar()
        eat(b':');eat(b'{')
        item={};names=set()
        while peek()!=b'}':
            if names:eat(b',')
            peek()
            m=NAME.match(raw,pos)
            need(m is not None and m[1] not in names)
            name=m[1];pos=m.end()
            eat(b':')
            names.add(name)
            if name not in FIELDS:
                pos=_skip(raw,pos)
                continue
            item[name]=scalar(name==b'sdc_id')
        eat(b'}')
        need(item.keys()==FIELDS and k==item[b'scenario_id'] and len(rows)<N)
        rows.append([k,str(item[b'sdc_id']),item[b'path'],item[b'sha256']])
    eat(b'}')
    need(peek() in (b',',b'}') and len(rows)==N)
    return rows

def index(rows,root):
    need(type(rows) is list and len(rows)==N)
    root=PurePosixPath(root)
    need(root.is_absolute() and '..' not in root.parts)
    refs={};paths=set()
    for row in rows:
        need(type(row) is list and len(row)==4 and all(type(s) is str and s and '\0' not in s for s in row))
        sid,ego,path,h=row
        p=PurePosixPath(path)
        need(str(p)==path and p.parent.parent==root and p.suffix=='.pkl' and '..' not in p.parts)
        need(sid not in refs and p not in paths and re.fullmatch('[a-f0-9]{64}',h) and len(set(h))>1)
        paths.add(p)
        refs[sid]=(ego,path,h)
    return refs

def packet(raw,pin,root):
    rows=project(raw,pin)
    index(rows,root)
    body=json.dumps(rows,ensure_ascii=True,allow_nan=False,separators=(',',':')).encode('ascii')
    need(0<len(body)<=LIMIT-65)
    return digest(body).encode('ascii')+b'\n'+body

def unpack(b,root,ordered):
    need(type(b) is bytes and 65<len(b)<=LIMIT and b[64:65]==b'\n')
    body=b[65:]
    need(digest(body).encode('ascii')==b[:64])
    refs=index(json.loads(body),root)
    need(len(ordered)==len(refs))
    seen=set();live=[]
    for i,(pos,sid,ego,out) in enumerate(ordered):
        need(type(pos) is int and i==pos and sid not in seen and sid in refs and type(out) is bool)
        seen.add(sid)
        person,path,h=refs[sid]
        need(person==ego)
        if not out:live.append((path,h))
    need(len(live)==5858)
    return live

class Batch:
    """In-memory count, always behind the exclusive on-domain batch claim."""
    def __init__(self):
        self.opened=False
        self.sent=set()
        self.buffer=None
    def start(self,read):
        need(not self.opened)
        self.opened=True
        self.buffer=read()
    def claim(self,role):
        need(self.opened and self.buffer is not None and role in ('06','07','08') and role not in self.sent)
        self.sent.add(role)
        return self.buffer
    def close(self):
        self.buffer=None
