import json,struct,hashlib,numpy as np
def menu(w):
    ids=w['roster']
    yield ('S0',ids,None,None)
    for kind in ('D','R','O'):
        for i in range(1,len(ids)):
            other=ids[:i]+ids[i+1:]
            if kind=='R':
                for j,actor in enumerate(w['outside']):
                    yield ('R:%d:%d'%(i,j),other+[actor],ids[i],actor)
            elif kind=='O':
                yield ('O:%d'%i,other+[ids[i]],ids[i],ids[i])
            else:
                yield ('D:%d'%i,other,ids[i],None)

def from_source(db,windows,receipt,progress):
    refs=[]
    seq=0
    for wi,w in enumerate(windows):
        wid=w['window_id']
        lookup={}
        for row in db.execute('SELECT action,model,seed,checkpoint_sha256,window_id,sdc_id,anchor,consumed_ids,outgoing,incoming,top_index,xy60,scores FROM predictions WHERE window_id=?',(wid,)):
            assert row[0] not in lookup
            lookup[row[0]]=row[1:]
        start=seq
        kd=hashlib.sha256()
        data=hashlib.sha256()
        for action,ordered,leaving,entering in menu(w):
            m,k,c,u,s,a,people,old,new,choice,path,score=lookup.pop(action)
            assert (m,k,c,u,s,a)==('ndpnet',receipt['seed'],receipt['checkpoint_sha256'],wid,w['sdc_id'],w['anchor'])
            assert a==20 and json.loads(people)==ordered and (old,new)==(leaving,entering)
            X=np.frombuffer(path,dtype='<f8').reshape(6,60,2)
            P=np.frombuffer(score,dtype='<f8').reshape(6)
            assert np.isfinite(X).all() and np.isfinite(P).all() and P.min()>=0 and P.max()<=1 and P.sum()>0
            assert choice==int(np.argmax(P))
            kd.update(json.dumps((seq,m,k,c,u,s,a,action,json.loads(people),old,new),separators=(',',':')).encode()+b'\n')
            data.update(seq.to_bytes(4,'little')+bytes([choice]))
            data.update(X[:,:30,:].tobytes(order='C'))
            data.update(score)
            seq+=1
        assert not lookup and seq-start==w['actions']
        refs.append([wid,start,seq-start,kd.hexdigest(),data.hexdigest()])
        if wi%250==0 or wi+1==len(windows):progress('INDEPENDENT_SOURCE',wi+1,seq)
    return refs

def read_file(stream,refs,writer_index,expected_count):
    full=hashlib.sha256()
    assert len(writer_index)==len(refs),'WINDOWS'
    pos=0
    for i,ref in enumerate(refs):
        wid,first,n,keys,block=ref
        assert writer_index[i]==ref,('KEY_OR_SLICE',wid)
        assert pos==first,'FIRST'
        payload=stream.read(n*2933)
        assert len(payload)==n*2933,'SHORT'
        for j in range(0,len(payload),2933):
            assert struct.unpack_from('<I',payload,j)[0]==pos,'ORDER'
            pos+=1
        assert hashlib.sha256(payload).hexdigest()==block,('SLICE',wid)
        full.update(payload)
    assert pos==expected_count and not stream.read(1),'LENGTH'
    return full.hexdigest()
