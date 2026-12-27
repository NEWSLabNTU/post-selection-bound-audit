"""Local surrogate for procfs and the original synthetic store. No live station or live entry."""
import hashlib,io,json,os,sys,types
from pathlib import Path
import mock_visit as F

def load(b):
    F.expect(F.sha(b)=='55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c','binding')
    body=b.decode('utf8').split("<<'SC_VISIT_27'\n",1)[1]
    F.expect(body.endswith('SC_VISIT_27\n'),'end')
    g={'__name__':'stand_in'}
    exec(body[:-len("SC_VISIT_27\n")],g)
    F.expect(g['EXPECTED_EXECUTABLE']=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8','signed interpreter')
    return g

def run(folder,case):
    g=load(sys.stdin.buffer.read())
    seen=[]
    entered=[]
    fixture=b'MTR CPU synthetic interpreter'
    # Only the simulated process has a synthetic binary and a matching reference.
    g['EXPECTED_EXECUTABLE']=F.sha(fixture)
    def pipe(name,mode):
        seen.append(name)
        F.expect(mode=='rb','binary')
        if name=='/proc/self/exe':
            return io.BytesIO(fixture if case!='exe' else fixture[:-1]+b'!')
        F.expect(name=='/proc/meminfo','member')
        v=b'MemAvailable:    2097152 kB\n'
        if case=='low':v=b'MemAvailable:    2097151 kB\n'
        if case=='duplicate':v+=v
        if case=='missing':v=b''
        return io.BytesIO(b'MemFree:   4000000 kB\n'+v)
    def affinity(pid):
        seen.append('pid='+str(pid))
        return set() if case=='empty' else {3}
    def allowed():
        entered.append('station')
        F.expect(case=='positive' and seen==['/proc/self/exe','/proc/meminfo','pid=0'],'gate order')
        data,policy=F.sample(g,'positive')
        store=F.Store(g,data,folder,'positive')
        code=g['visit'](store,policy)
        entered.extend([len(store.reads),store.block_verified])
        return code
    g.update(open=pipe,os=types.SimpleNamespace(sched_getaffinity=affinity),station=allowed)
    code=g['resource_entry']()
    with (folder/'observed.json').open('xb') as f:
        f.write(F.doc(dict(paths=seen,entered=entered,code=code,pid=os.getpid())))
    return code
if __name__=='__main__':
    sys.exit(run(Path(sys.argv[1]),sys.argv[2]))
