import json,re
from cell_k import need

TOKEN=re.compile(rb'"|[\[\]{}]')

SEP=re.compile(rb'[^ \r\n\t]')

END=re.compile(rb'[,}\]]')

def nonspace(b,i):
    m=SEP.search(b,i)
    need(m is not None,'short')
    return m.start()

def string_end(b,i):
    while True:
        j=b.find(b'"',i+1)
        need(j!=-1,'string')
        p=j-1
        while b[p:p+1]==b'\\':p-=1
        if (j-p)%2:return j+1
        i=j

def skip(b,i):
    if b[i]==34:return string_end(b,i)
    if b[i] not in (91,123):
        m=END.search(b,i)
        need(m is not None,'scalar-end')
        return m.start()
    stack=[b[i]]
    i+=1
    while stack:
        m=TOKEN.search(b,i)
        need(m is not None,'nested')
        i=m.start()
        k=b[i]
        if k==34:
            i=string_end(b,i)
            continue
        if k in (91,123):stack.append(k)
        else:need(k==stack.pop()+2,'bracket')
        i+=1
    return i

def limits(b,i):
    need(b[i]==91,'array')
    i=nonspace(b,i+1)
    if b[i]==93:return
    while True:
        j=skip(b,i)
        yield i,j
        i=nonspace(b,j)
        if b[i]==93:return
        need(b[i]==44,'array-separator')
        i=nonspace(b,i+1)

def structure(b,i,mode):
    if mode=='length':
        return sum(1 for _ in limits(b,i))
    result=[]
    for left,_ in limits(b,i):
        cols=limits(b,left)
        head=next(cols,None)
        need(head is not None,'kind')
        name=json.loads(b[head[0]:head[1]])
        if name!='R':
            result.append([name])
            continue
        indexes=tuple(cols)
        need(len(indexes)==2,'R-width')
        pos=[json.loads(b[x:y]) for x,y in indexes]
        need(all(type(v) is int for v in pos),'positions')
        result.append([name]+pos)
    return result

def pick(b,schema):
    # For an already issued JSON object. Walk boundaries of unrequested fields,
    # never build unrequested objects or parse scores outside the projection.
    def obj(i,want):
        need(b[i]==123,'object')
        result={};seen=set()
        i=nonspace(b,i+1)
        if b[i]==125:return result,i+1
        while True:
            need(b[i]==34,'key')
            j=string_end(b,i)
            name=json.loads(b[i:j])
            need(name not in seen,'duplicate')
            seen.add(name)
            i=nonspace(b,j)
            need(b[i]==58,'colon')
            i=nonspace(b,i+1)
            if name not in want:i=skip(b,i)
            elif want[name] in ('length','layout'):
                result[name]=structure(b,i,want[name])
                i=skip(b,i)
            elif want[name]==1:
                j=skip(b,i)
                result[name]=json.loads(b[i:j])
                i=j
            else:result[name],i=obj(i,want[name])
            i=nonspace(b,i)
            if b[i]==125:return result,i+1
            need(b[i]==44,'separator')
            i=nonspace(b,i+1)
    data,end=obj(nonspace(b,0),schema)
    need(SEP.search(b,end) is None,'trailing')
    return data
