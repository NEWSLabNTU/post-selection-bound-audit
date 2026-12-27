import struct,json,hashlib
def write(db,windows,output,actions,seed,weight,progress):
    seq=0
    keys=[]
    total=hashlib.sha256()
    for i,w in enumerate(windows):
        index={}
        for row in db.execute("SELECT * FROM predictions WHERE window_id=?",(w['window_id'],)):
            model,k,ck,wid,sdc,a,key,ids,x,y,top,xy,sc=row
            assert key not in index
            index[key]=row
        rawkeys=hashlib.sha256()
        first=seq
        buf=bytearray()
        for key,actors,x,y in actions(w):
            row=index.pop(key)
            assert row[:7]==('ndpnet',seed,weight,w['window_id'],w['sdc_id'],20,key)
            assert json.loads(row[7])==actors and row[8:10]==(x,y)
            assert len(row[11])==5760 and len(row[12])==48
            physical=[seq,*row[:7],actors,x,y]
            rawkeys.update((json.dumps(physical,separators=(',',':'))+'\n').encode('ascii'))
            buf.extend(struct.pack('<IB',seq,row[10]))
            for mode in range(6):buf.extend(row[11][960*mode:960*mode+480])
            buf.extend(row[12])
            seq+=1
        assert not index and seq-first==w['actions'] and len(buf)==2933*w['actions']
        keys.append([w['window_id'],first,seq-first,rawkeys.hexdigest(),hashlib.sha256(buf).hexdigest()])
        output.write(buf)
        total.update(buf)
        if i%250==0 or i+1==len(windows):progress('EXPORT',i+1,seq)
    return keys,total.hexdigest()
