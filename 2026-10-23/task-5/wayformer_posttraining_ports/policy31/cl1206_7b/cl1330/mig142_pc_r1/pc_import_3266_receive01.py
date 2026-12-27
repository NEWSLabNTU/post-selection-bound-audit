"""PC receipt, own #3266 only and pinned software evidence. No remote call."""
from pathlib import Path
import sys,hashlib,json,datetime as dt,traceback
T=Path(r'D:\Codex\2026-10-23\task-5')
P=T/'cl471_wayformer_training/remote/ssh142_log/3266_10.2.15.142'
C=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/service142/lock3265_pc/check3265.sh'
A=T/'cl1330_keyan10/wf/approval22/preflight13/sw142_pc01/issue_WF142_SOFTWARE_ONLY/accepted.json'
def h(b):
    return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise ValueError(k)
def main():
    print('PC_ONLY',P,'source',h(Path(__file__).read_bytes()))
    raw={x:(P/x).read_bytes() for x in ('meta.json','request.txt','stdout.txt','stderr.txt')}
    for x,b in raw.items(): print('original',x,len(b),h(b))
    m=json.loads(raw['meta.json'])
    print('meta',m)
    eq('SSH',(m['n'],m['host'],m['rc']),(3266,'10.2.15.142',0))
    t0,t1=[dt.datetime.fromisoformat(m[k]) for k in ('start','end')]
    eq('window',dt.datetime.fromisoformat('2026-12-22T13:56:19+08:00')<=t0<=t1<dt.datetime.fromisoformat('2026-12-22T15:56:04+08:00'),True)
    req=C.read_bytes()
    eq('script',h(req),'d40d99d13ba34863a78bf29fadcf73ae0b235f94c5cce967ec479525136d7f6b')
    eq('request_sha256',m['request_sha256'],h(req))
    eq('PC request.txt after Windows text newline normalization',raw['request.txt'].replace(b'\r\n',b'\n')==req,True)
    for k in ('stdout','stderr'): eq(k,h(raw[k+'.txt']),m[k+'_sha256'])
    eq('stderr bytes',len(raw['stderr.txt']),0)
    a=A.read_bytes()
    eq('accepted',h(a),'c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537')
    prior=json.loads(a)
    result=json.loads(raw['stdout.txt'])
    eq('canonical stdout',raw['stdout.txt']==json.dumps(result,sort_keys=True,separators=(',',':')).encode()+b'\n',True)
    want=dict(check='WF142_IMPORT_ONLY',n_install=prior['n'],done=prior['result']['done'],original_files=29,
        numpy='2.2.6',same_objects=True,same_paths_and_hashes=True,sys_path_unchanged=True,symbols=True,
        binding='16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46',
        ends='b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6',
        imported=['split','census','receive','relay30','channel30','prior30','attach142','port30_142','endpoint142'])
    anchors=result.pop('anchors')
    eq('receipt',result,want)
    eq('NumPy names',[x['name'] for x in anchors],['numpy','numpy._core._multiarray_umath'])
    for x in anchors:
        print('observed only, no historical digest',x)
        eq('venv path and hash format',x['path'].startswith('/home/thsxw/cl464/venv310/') and len(bytes.fromhex(x['sha256']))==32,True)
    print('MATCH IMPORT ONLY. No handshake or research task.')
with (Path(__file__).parent/'records'/'pc_import_3266_receive01.txt').open('x',encoding='utf-8') as out:
    sys.stdout=out
    try: main()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: sys.stdout=sys.__stdout__
