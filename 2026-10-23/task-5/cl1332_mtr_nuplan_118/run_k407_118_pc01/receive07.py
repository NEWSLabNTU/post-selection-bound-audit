"""PC-only reading of an already closed, single administrative transcript."""
import hashlib,json,os,re,sys,traceback
from pathlib import Path
from datetime import datetime
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
SPEC={"F":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/k407_118_F01.txt","cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_F01.pins.json","1f5c20325c6c8d58a018d87f855f9056a386cfb9655fb9afb5364a1940a6c4f8","cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_F01.sh","c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b","93ee4e8dab2286ada1f6a7d4892d50946a64797c6471ae3bfe81a4606f82c45e"],"C":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/k407_118_C01.txt","cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_C01.pins.json","30cf8b02fef902bef2d740872b78cce822565cd2ac7a55d70c7388070067824d","cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/K407_C01.sh","077b3599c85aa95500848707767c0783a34d3f37a6875ecc6af368bf6bb365ff","1e790919a70ab4bb2c2fd54173828890637a6ad6fbcf6935926bd6e7198cbea3"]}
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y or type(x)!=type(y): raise ValueError(k)
def h(b):return hashlib.sha256(b).hexdigest()
def main(tag,code):
    f,p,hp,s,hs,hr=SPEC[tag]
    buf=(T/f).read_bytes()
    print('log',f,h(buf),len(buf),'receiver',h(Path(__file__).read_bytes()))
    eq('process exit (from original PC session)',int(code),0)
    eq('entry',h((T/s).read_bytes()),hs)
    pins=(T/p).read_bytes()
    eq('pins',h(pins),hp)
    plan=json.loads(pins)
    a=buf.decode('utf8').splitlines()
    def one(prefix):
        found=[l[len(prefix):] for l in a if l.startswith(prefix)]
        eq('count '+prefix,len(found),1)
        return found[0]
    t0,t1=[datetime.fromisoformat(one(k)) for k in ('PC_START ','PC_END ')]
    eq('PC start and end '+t0.isoformat()+' '+t1.isoformat(),t0<t1 and all(t.utcoffset().total_seconds()==28800 for t in (t0,t1)),True)
    eq('script',one('SCRIPT '),str(T/s))
    eq('script_sha',one('SCRIPT_SHA256 '),hs)
    eq('SSH',one('SSH_EXIT '),'0')
    card=one('0, ').split(', ')
    uuid='GPU-24d17003-cd42-7adc-fa80-2da689e6f151'
    eq('card',card[:2],[uuid,'NVIDIA GeForce RTX 4090'])
    print('observed driver and initial free; increment applied by supervisor',card[2:],plan['mib'])
    req=one('REQUEST ').split()
    eq('request',[req[0],req[2]],['K407_'+tag+'01',hr])
    base=one('BASE ')
    eq('reference',base.split()[:2],[plan['head'],plan['ledger']])
    free=json.loads(base.split(' free_B ')[1].split(' needed_B ')[0])
    need=list(map(int,base.split(' needed_B ')[1].split()))
    eq('floors',need,[40000000000,500000000000])
    eq('space '+str(free),len(free)==2 and all(x>=y for x,y in zip(free,need)),True)
    eq('supervisor',one('SUPERVISE_EXIT '),'0')
    pin,j=one('PACKING ').split(' ',1)
    d=json.loads(j)
    eq('receipt',h((json.dumps(d,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode()),pin)
    for k,v in dict(seed=20261007,pair='K4f' if tag=='F' else 'K4c',cuda=uuid,driver=plan['prog0'][1],
          job=plan['j0'],matmul='highest',workers=[0]*(2 if tag=='F' else 8),windows=32,actions=18832,
          comparable=True,original_holds=True,byte_all=True,eligible=True,byte_equal_actions=18832,
          original_equal_actions=18832,byte_equal_by_field=dict.fromkeys(('traj','probs','kept_ids','kept_traj','top1'),18832)).items():
        eq(k,d[k],v)
    for k in ['header','ledger']:
        eq(k+' count',len(d[k]),2)
        eq(k+' base',d[k][0],plan['head' if k=='header' else k])
    for name,sha in [('new header',d['header'][1]),('new ledger',d['ledger'][1]),('original comparison',d['cmp_sha256'])]:
        eq(name+' '+sha,bool(re.fullmatch('[0-9a-f]{64}',sha)),True)
    eq('real terminal',one('END_K407 '),'0')
    if tag=='F':
        eq('C request',h((T/SPEC['C'][3]).read_bytes()),SPEC['C'][4])
        eq('C record occupied',os.path.lexists(T/SPEC['C'][0]),False)
    eq('unchanged',h((T/f).read_bytes()),h(buf))
    print('PASS',tag,'only')
if __name__=='__main__':
    tag,code=sys.argv[1:]
    with (W/('records/receive_'+tag+'.txt')).open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:main(tag,code)
        except Exception:
            traceback.print_exc()
            sys.exit(1)
