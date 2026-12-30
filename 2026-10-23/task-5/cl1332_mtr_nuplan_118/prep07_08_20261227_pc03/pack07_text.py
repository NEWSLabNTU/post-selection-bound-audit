"""Offline only. Materialize one separately reviewable request per packing."""
from pathlib import Path
import base64,difflib,hashlib,importlib.util,json,re,sys,traceback,zlib
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
FILES={"program":["cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py","9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79"],"formal":["cl1332_mtr_nuplan_118/jobs_w2/gpu1_formal_off_s07.json","3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f"],"cert":["cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07/prod_r1/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json","25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276"],"eval":["cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07/prod_r1/payload/EVAL_07_118_GPU1.json","48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2"],"judge":["cl1332_mtr_nuplan_118/exec/s08_seed/tools/judge_k4.py","87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0"],"compare":["cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/compare_ledgers.py","8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"],"gpu1":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/s07_checks_wait_02.txt","465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a"],"weights":["cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/a1_rebind_01/replacement/payload/WEIGHTS_07_E40.json","8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7"],"a1":["cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/a1_rebind_01/replacement/payload/A1_DERIVED_FROM_06_SEED07.json","b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb"],"builder":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py","643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192"],"chain":["cl1332_mtr_nuplan_118/exec/s07_r1/tools/chain_checks_s07.sh","2f21cb0da4d866b1a9daad5b11a357b4cc76980f74d08c77363366febac4c928"],"port":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"core":["cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/k407.py","b8debaceb2da0fd99a2600a4b1dc3ef531e3531a29817cf80de361b742b736ab"]}
HIST={"F":{"head":"b1d9a4ed14e5d3caf2fd1c7e5fcc2d5cd8c7da468b22e4ee1844ee454fb41f4b","ledger":"8e01c7f0f343d3cdf939d97d0d0c1d05342dcbe3b95818c18a1810ba3bf127da"},"C":{"head":"04fd6d889120072230e21d1c319b04cd333f5a112b3104046494914e83592c6a","ledger":"55ce794036543aa0185c558c36dedb9e0cd22ab5d61bd11d806811cb7998e7cb"}}
G1='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
G0='GPU-24d17003-cd42-7adc-fa80-2da689e6f151'
E='/home/thsxw/mtr_eval_118_20261212'
P=E+'/prod_r1'
PY='/home/thsxw/cl820/cl823/venv/bin/python'
def sha(x): return hashlib.sha256(x).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def raw(x):return (json.dumps(x,indent=1,sort_keys=True)+'\n').encode()
def put(f,data):
    with f.open('xb') as dst:dst.write(data)
    print(f.relative_to(T),sha(data),len(data))
def main():
    print('PC source only',sha(Path(__file__).read_bytes()),'numpy location',importlib.util.find_spec('numpy'))
    buf={}
    for k,(fn,pin) in FILES.items():
        buf[k]=(T/fn).read_bytes()
        eq(k,sha(buf[k]),pin)
    deny=re.compile(next(x for x in buf['port'].decode().splitlines() if x.startswith('DENY')).split('r"',1)[1].rsplit('"',1)[0])
    envline=next(l for l in buf['chain'].decode().splitlines() if l.startswith('ENVV='))
    env=dict(x.split('=',1) for x in envline.split('"')[1].replace('$E',E).split())
    s=buf['program'].decode()
    for a,b in [(G1,G0),('outside 118 GPU1 s07 binding','outside 118 GPU0 s07 binding'),("row[:3] != ['1', card, name]","row[:3] != ['0', card, name]")]:
        eq('one edit '+a,s.count(a),1)
        s=s.replace(a,b)
    prog=s.encode()
    eq('one UUID in config',buf['eval'].count(G1.encode()),1)
    cfg=buf['eval'].replace(G1.encode(),G0.encode())
    out=W/'requests07'
    out.mkdir()
    put(out/'ledger_4090_s07_g0.py',prog)
    put(out/'EVAL_07_118_GPU0.json',cfg)
    diffs=[]
    def compare(name,old,new):
        diffs.extend(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),name+'.GPU1',name+'.GPU0'))
    compare('ledger',buf['program'],prog)
    compare('eval',buf['eval'],cfg)
    for tag,key,number,mib in [('F','formal',109,13312),('C','cert',112,6949)]:
        base=json.loads(buf[key])
        name='K407_'+tag+'01'
        root=P+'/'+name
        line=buf['gpu1'].decode().splitlines()[number-1]
        record=json.loads(line[7:])
        eq(tag+' old reference',[record['job'],record['job_sha256'],record['header_sha256'],record['ledger_jsonl_sha256']],
           [base['name'],sha(buf[key]),HIST[tag]['head'],HIST[tag]['ledger']])
        target={**base,'gpu_uuid':G0,'formal_config':root+'/EVAL_07_118_GPU0.json','formal_config_sha256':sha(cfg)}
        for col in ('name','ctl','out','spool'):target[col]=base[col].replace('gpu1_','gpu0_')
        job=raw(target)
        compare(key,buf[key],job)
        put(out/(name+'.json'),job)
        p=dict(**HIST[tag],P=P,env=env,root=root,run=json.loads(buf['weights'])['run_id'],weights=sha(buf['weights']),
            a1=sha(buf['a1']),builder=sha(buf['builder']),mib=mib,j0=sha(job),j1=sha(buf[key]),
            prog1=['ledger_4090_s07_pc.py',sha(buf['program'])],prog0=['ledger_4090_s07_g0.py',sha(prog)])
        data={'base.json':buf[key],'target.json':job,'ledger_4090_s07_g0.py':prog,'EVAL_07_118_GPU0.json':cfg,
              'judge_k4.py':buf['judge'],'compare_ledgers.py':buf['compare'],'k407.py':buf['core']}
        p['files']={k:sha(v) for k,v in data.items()}
        put(out/(name+'.pins.json'),raw(p))
        archive=json.dumps([p,{k:base64.b64encode(v).decode() for k,v in data.items()}],sort_keys=True).encode()
        body="""nvidia-smi -i 0 --query-gpu=index,uuid,name,driver_version,memory.free --format=csv,noheader || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
__PY__ -IB -u - <<'END_K407_PC'
from pathlib import Path
import base64, hashlib, json, os, sys, time, zlib
raw=zlib.decompress(base64.b64decode('__PACK__'))
def digest(x): return hashlib.sha256(x).hexdigest()
if digest(raw)!='__SHA__' or sys.executable!='__PY__': raise SystemExit(2)
p,body=json.loads(raw)
root=Path(p['root'])
data={k:base64.b64decode(v) for k,v in body.items()}
if {k:digest(v) for k,v in data.items()}!=p['files']: raise SystemExit(2)
root.mkdir(mode=0o700)
for k,v in data.items():
    with (root/k).open('xb') as f: f.write(v)
    if (root/k).read_bytes()!=v: raise SystemExit(2)
print('REQUEST',root.name,time.time(),digest(raw),flush=True)
ns={'__name__':'k407'}
exec(compile(data['k407.py'],'k407.py','exec'),ns)
raise SystemExit(ns['run'](root,p,data))
END_K407_PC
"""
        body=body.replace('__SHA__',sha(archive)).replace('__PY__',PY)
        orig=T/'cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07'
        eq(tag+' pins bytes',sha((orig/(name+'.pins.json')).read_bytes()),sha(raw(p)))
        eq(tag+' job bytes',sha((orig/(name+'.json')).read_bytes()),sha(job))
        if tag=='F':
            original=(orig/'K407_F01.sh').read_bytes()
            eq('formal retained',sha(original),'c2bc780db321ae9aa370765bd8e7b1e43287f06928781d9787e76af7576ae51b')
            body=original.decode()
            encoded=re.search(r"b64decode\('([A-Za-z0-9+/=]+)'\)",body)[1]
            unpacked=zlib.decompress(base64.b64decode(encoded,validate=True))
            eq('formal archive',sha(unpacked),sha(archive))
            pro,parts=json.loads(unpacked)
            decoded={k:base64.b64decode(v,validate=True) for k,v in parts.items()}
        else:
            def literal(buf):
                s=buf.decode('utf8').replace('\\','\\\\').replace('\r','\\r').replace("'''","\\'\\'\\'")
                return "'''\n"+s+"\n'''"
            view="text_parts={\n"+''.join(repr(k)+':'+literal(v)+',\n' for k,v in data.items())+'}\n'
            view+="pin_text="+literal(raw(p))+"\n"
            view+="data={k:v[1:-1].encode('utf8') for k,v in text_parts.items()}\np=json.loads(pin_text[1:-1])\n"
            view+="raw=json.dumps([p,{k:base64.b64encode(v).decode() for k,v in data.items()}],sort_keys=True).encode()\n"
            body=body[:body.index('raw=zlib.decompress')]+view+body[body.index('def digest(x)'):]
            eq('original rejected archive identity',sha(archive),'1e790919a70ab4bb2c2fd54173828890637a6ad6fbcf6935926bd6e7198cbea3')
            eq('inner sentinel collision',body.splitlines().count('END_K407_PC'),1)
            import ast
            a,b=ast.parse(body[body.index('text_parts={'):body.index("data={k:v[1:-1]")]).body
            decoded={k:v[1:-1].encode() for k,v in ast.literal_eval(a.value).items()}
            pro=json.loads(ast.literal_eval(b.value)[1:-1])
        ast_src=body.split("<<'END_K407_PC'\n",1)[1].rsplit('\nEND_K407_PC',1)[0]
        compile(ast_src,name,'exec')
        eq(tag+' pins',sha(raw(pro)),sha(raw(p)))
        eq(tag+' members',sorted(decoded),sorted(data))
        for k,v in data.items():
            eq(tag+' raw '+k,sha(decoded[k]),p['files'][k])
            eq(tag+' equal '+k,decoded[k]==v,True)
            eq(tag+' plaintext '+k,deny.findall(decoded[k].decode()),[])
        eq(tag+' first command',body.startswith('nvidia-smi'),True)
        eq(tag+' denied words',deny.findall(body),[])
        if tag=='C':put(out/(name+'.sh'),body.encode())
    put(out/'PACK_CHANGE.diff',''.join(difflib.unified_diff((T/'cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/pack07.py').read_text(encoding='utf8').splitlines(True),Path(__file__).read_text(encoding='utf8').splitlines(True),'pc02/pack07.py','pc03/pack07_text.py')).encode())
    put(out/'DIFF07.txt',''.join(diffs).encode())
if __name__=='__main__':
    with (W/'records/pack07_text.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try: main()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
