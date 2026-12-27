"""In-memory stand-in. Never invokes the shell, station(), Disk or an SSH binary."""
import sys,os,json,hashlib,time,traceback
from pathlib import Path
import numpy as np
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def doc(x):return wire(x)+b'\n'
def expect(x,s):
    if not x:raise RuntimeError(s)
def station_source(b):
    expect(sha(b)=='1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10','request')
    prefix,body=b.decode('utf8').split("<<'SC_VISIT_27'\n")
    expect(body.endswith("SC_VISIT_27\n"),'end')
    g={'__name__':'pc_rehearsal'}
    exec(body[:-len("SC_VISIT_27\n")],g)
    return g
def blob(s,k,h,a,swap):
    head=dict(h,version=1,seed=s,arm=k,arrays=[[name,list(x.shape)] for name,x in a.items()])
    if swap:
        # Only the label map changes. Retain both data ranges and the original decision flags.
        for field in head['arrays']:field[0]={'C|F0':'CG|F0','CG|F0':'C|F0'}.get(field[0],field[0])
    return doc(head)+b''.join(np.asarray(v,'<f8').tobytes() for v in a.values())
def sample(g,case):
    A=g['A']
    n=16
    i=np.arange(n)
    own=i<(4 if case=='small' else 15)
    on=own&(i>0)
    index,order=sha(b'fictional-index'),sha(b'fictional-order')
    fake={}
    G=np.random.Generator(np.random.PCG64(20261115)).integers(0,n,(20000,n))
    prefix=sha(G[:2000].astype('<i8').tobytes())
    def put(k,y):
        expect(k not in fake,'collision')
        fake[k]=y if type(y) is bytes else doc(y)
        return sha(fake[k])
    def admin(name,y):return put(A.ROOT+'/admin/'+name+'.json',y)
    sample_table=dict(line='MTR-F',seeds=A.SEEDS,beside_the_tables={'passers':A.SEEDS},
                      small_cells='n <= 4: n only',gates={})
    for j,(s,step) in enumerate(zip(A.SEEDS,g['STEPS'])):
        folders=[A.ROOT+'/records_%d/stage_01'%s]
        if j==1:folders.append(g['SPARE']+'/records_%d/finish_01'%s)
        admin('PRELABEL_%d'%s,dict(seed=s,index=index,release=sha(b'foreign') if case=='front' and j==2 else A.RELEASE,windows=n))
        admin('EXIT_%d_01'%s,dict(rc=0,at=step[0],seconds=step[1],peak_mb=step[2],out=sha(b'fine'),err=sha(b'')))
        admin('CHECK_%d_01'%s,dict(out='seed %d, %d windows, gate passed\nF ACCEPTED, C accepted\n'%(s,n),err='',rc=0,folders=folders))
        B=3.+j+i/8
        S=B+on*(16.*(i+1)+j)
        vectors={'baseline':B,'S|F0':S,'Sdonor|F0':S-(j+1)*(i+1)*on}
        flags={'replaceable':own,'S|F0':own,'Sdonor|F0':on}
        for k,name in enumerate(('N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6|F0','N6-1se','C|F0','CG|F0','M1'),1):
            if case=='nine' and k==10 and j==2:continue
            flags[name]=own if k==8 or (k==9 and case=='zero') else on
            vectors[name]=S-(k*(i-6.) if k!=10 else 5.*((i%2)*2-1))*on
        if case!='tie':vectors['C|F0'][0]+=4.
        if case=='zero':vectors['CG|F0'][0]+=1.
        if case=='mask' and j==2:flags['replaceable']=own&(i!=1)
        receipts={'F':sha(('fictional-'+str(s)).encode())}
        meta=dict(source=receipts['F'],index=index,gate={'pass':True})
        table=dict(resampling=dict(replicates=2000,scenarios=n,indices_sha256=prefix),
                   H=dict(mean=110.+j,ci95=[103.+j,114.+j],n=n))
        sample_table['gates'][str(s)]=table
        counts={k:dict(acted=int(x.sum()),abstained=int((own&~x).sum()),not_replaceable=int((~own).sum()))
                for k,x in flags.items() if k!='replaceable'}
        for k,h,a in [('F_statistics',dict(meta,table=table,unit='mm'),vectors),
                      ('F_acted',dict(meta,order_sha256=order,counts=counts),flags),
                      ('F_product',dict(meta,eps=1e-7),{'W2':6.*(i-6.)*on})]:
            raw=blob(s,k,h,a,case=='swapped' and k=='F_statistics' and j==0)
            receipts[k]=put(folders[-1]+'/'+k,raw)
        if case=='ambiguous' and j==1:put(folders[0]+'/F_statistics',fake[folders[1]+'/F_statistics'])
        h=dict(seed=s,index=index,receipts=receipts,unrecorded={})
        admin('HANDED_%d'%s,dict(release=A.RELEASE,seed=s,handed=h,closed='by the process of the read',
                               acceptance=0,judged='none',folders=folders,open=[],differs=[]))
    if case=='H':sample_table['gates'][str(A.SEEDS[0])]['H']['mean']+=1.
    table=[A.HEAD]
    w=6.*(i-6.)*on
    interval=np.quantile(w[G].mean(1),[.025,.975])
    for label in [*map(str,A.SEEDS),'joint']:
        row=['MTR-F',label,'mm']+['0.0']*24+['']*6
        row[15:18]=list(map(lambda z:repr(float(z)),[w.mean(),*interval]))
        if label=='joint':
            row[31:]=['0.0','0.0']
            row[21]=repr(float((4.+i/8+on*(16.*(i+1)+1.)).mean())+(1 if case=='donor' else 0))
            if case=='w2':row[17]=repr(float(np.nextafter(interval[1],np.inf)))
        table.append(row)
    primary=('\n'.join('\t'.join(row) for row in table)+'\n').encode('ascii')
    pins={name:sha(name.encode()) for name in A.KEYS}
    pins['primary']=put(A.MAIN,primary)
    pins['statistics']=put(g['STATS'],sample_table)
    pins['exit']=put(A.RECORD,dict(pins,line='MTR-F',status=0,note=A.NOTE,passers=A.SEEDS,
                      offered=['primary','supplement'],at_ns=A.LOW+1,second_read_requested=False,
                      **{k+'_note':'recorded' for k in A.NOTES}))
    put(A.EXIT,dict(rc=0,at=A.END,seconds=50.1,peak_mb=1123,out=sha(b'passed'),err=sha(b'')))
    substitute={'disclosures':{'standin':1},'order_control':{'standin':2}}
    A.CONTROL={k:sha(wire(v)) for k,v in substitute.items()}
    put(A.STEP,dict(substitute,release=A.RELEASE,folder=A.FOLDER,status=0,note=A.NOTE,pins=pins,
         acceptance=2,seconds=50,peak_mb=1000,err='',out='HELD item 12b, arm F, 20261006: 1 cells with four or fewer windows\nCOMPLETE, some values held back\n'))
    receipt=doc(dict(main=primary.decode(),held=[['profile/12b/F','small_cell']]))
    policy=dict(n=n,main=sha(primary),listing=sha(b'field\tcategory\nprofile/12b/F\tsmall_cell\n'),
                received=sha(receipt),ref=g['REF'],tol=1e-7)
    return fake,policy

class Store:
    def __init__(self,g,data,folder,case):
        self.reads={}
        self.data,self.stats,self.folder,self.case=data,g['STATS'],folder,case
        self.block_verified=False
        self.resolves=0
    def same(self):
        expect(all(sha(self.data[k])==v for k,v in self.reads.items()),'changed')
    def locate(self,folders,k):
        self.resolves+=1
        found=[d+'/'+k for d in folders if d+'/'+k in self.data]
        expect(len(found)==1,'position')
        return found[0]
    def read(self,path):
        expect(path not in self.reads,'twice')
        if self.case=='positive' and path==self.stats:
            t=time.monotonic()+35.
            p=self.folder/'ack'
            while not p.is_file() and time.monotonic()<t:time.sleep(.025)
            expect(p.is_file(),'first-ack')
            custody=self.folder/'custody'/'packet'
            proof=(custody/'first.proof.json').read_bytes()
            expect(json.loads(proof)['member']==sha((custody/'first.json').read_bytes()),'not-durable')
            self.block_verified=True
        data=self.data[path]
        self.reads[path]=sha(data)
        return data
def run(folder,case):
    g=station_source(sys.stdin.buffer.read())
    fake,policy=sample(g,case)
    store=Store(g,fake,folder,case)
    def fault(x,y):
        text=g['PROGRAMS']['first']
        expect(text.count(x)==1,'injection')
        g['PROGRAMS']['first']=text.replace(x,y)
    if case=='operand':fault("actual=[r.t['CG|F0']","actual=[r.t['C|F0']")
    if case=='control':fault('allw=np.ones(n,bool)','allw=rows[0].own')
    code=g['visit'](store,policy)
    with (folder/'mock.json').open('xb') as f:
        f.write(doc(dict(rc=code,reads=len(store.reads),locates=store.resolves,
                        sealed=sum(k.endswith(g['KINDS']) for k in store.reads),
                        block_verified=store.block_verified,supervisor=os.getpid())))
    return 87 if case=='ssh' and code==0 else code
if __name__=='__main__':
    sys.exit(run(Path(sys.argv[1]),sys.argv[2]))
