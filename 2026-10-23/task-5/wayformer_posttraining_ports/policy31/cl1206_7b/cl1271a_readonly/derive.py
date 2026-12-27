"""PC only. Print three tab-delimited argument triples. No launcher or host call."""
import csv, hashlib, io, json, re, sys
from pathlib import Path
Z=Path(__file__).resolve().parent
T=Z.parents[3]
D=T/'cl1271_wayformer_b_issuance'
BASE='/home/thsxw/cl788/wf1206'
def need(ok,label):
    if not ok: raise ValueError(label)
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p,h):
    need(p.resolve(strict=True)==p and p.is_relative_to(T),p)
    b=p.read_bytes()
    need(sha(b)==h,p)
    return b
def rows(b): return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig')),delimiter='\t'))
def derive():
    spec=read(D/'DISPATCH_CL1271A_241_READONLY.md','1d574a73eb553b8d8df5b133d4eed573d2175ac30235d47e3a7909a905b1e7a0')
    gate=read(D/'CLAIMS_DISPATCH_CL1271A_241_READONLY.txt','06001193c36594f0313db23564bae2f8d3465a2936ba5730d08d01f0351d880a')
    def passed(r,b):return r.splitlines()[1].decode()=='draft sha256 after fill: '+sha(b) and r.strip().endswith(b'RESULT: PASS')
    need(passed(gate,spec),'receipt')
    pins={int(i):(T/p,h) for i,p,h in re.findall(r'^C(\d+) \| (?:sha|exec) \| T5\\(.+) \| ([a-f0-9]{64})\s*$',spec.decode(),re.M) if int(i)<=42}
    data={i:read(*pins[i]) for i in range(1,43)}
    def h(i): return sha(data[i])
    def path(i): return str(pins[i][0])
    def obj(i): return json.loads(data[i])
    need(all(passed(data[r],data[f]) for r,f in [(30,5),(31,6),(38,37)]),'review and placement')
    src=obj(2)
    need(src['decision_sha256']==h(1) and src['decision_path']==path(1) and src['launch_authorized'] is False,'source')
    need(src['signed_documents']==[dict(path=path(i),sha256=h(i)) for i in range(3,7)],'signed attachments')
    need(src['owner']=='负责人' and src['scope']=='CL1206_DEV_BLIND_FIT_ONLY' and all(x in data[36].decode() for x in [h(1),h(2),src['user_message_id'],src['thread_id']]),'identity')
    issued=rows(data[7]); proposals=rows(data[4]); placed=rows(data[39]); receipt=obj(40)
    need(len(issued)==len(proposals)==len(placed)==9 and receipt['issued_index_sha256']==h(7) and receipt['manifest_sha256']==h(39) and receipt['dependencies_sha256']==h(41),'placement links')
    reviews=rows(data[42])
    need(len(reviews)==12 and all(r['sha256']==r['cloud_sha256'] for r in reviews) and {r['local_path']:r['sha256'] for r in reviews}=={path(i):h(i) for i in [*range(8,18),23,24]},'review list')
    t=obj(17)
    need(t['launcher']==h(23) and t['shell']==h(24),'entry pins')
    order=[line[66:] for line in data[22].decode().splitlines()]
    manifest={line[66:]:line[:64] for line in data[22].decode().splitlines()}
    need(len(order)==len(manifest)==43 and manifest['launch/blindfit_launch.sh']==h(24),'production entries')
    need(data[22]==''.join(manifest[n]+'  '+n+'\n' for n in order).encode(),'manifest layout')
    files={}
    old=rows(read(Z.parent/'cl1258_place/PLACEMENT_49.tsv','40d3d1664b50f55730a704552a9a0de5c16fde17eabe2c3f6cfd1630e57216fb'))
    need(len(old)==49,'CL1258')
    for r in old+placed:
        p=r['target']
        size=r['size'] if 'size' in r else r['bytes']
        digest=r['final'] if 'final' in r else r['final_sha']
        need(r['status']=='MATCH' and p not in files and p.startswith(BASE+'/'),'prior file')
        files[p]=[digest,int(size),int(r['device']),int(r['inode'])]
    for r in rows(data[41]):
        i=int(r['claim'])
        need(files[r['target']][:2]==[h(i),len(data[i])] and r['sha256']==h(i) and r['source']==path(i),'CL1271 pins')
    for n in order:
        need(files[BASE+'/code/'+n][0]==manifest[n],n)
    triples=[]; links=[]
    for key,d in sorted(t['systems'].items()):
        j=next(i for i in range(18,21) if str(obj(i)['system'])==key)
        b=obj(j); seed=b['system']; attempt='wf%d_a01'%seed
        need('- '+attempt+'：同意签发 B。' in data[1].decode().splitlines() and attempt in data[36].decode(),'signed attempt')
        need(d['binding']==h(j) and d['manifest']==h(22) and d['plan']==h(29) and b['code']==manifest and b['run_root']==BASE+'/runs/'+key,'binding')
        for kind in ('unlock','release','owner'):
            name=key+'.'+kind+'.json'
            (pos,)=[k for k,r in enumerate(issued) if r['file']==name]
            row=issued[pos]; dest=BASE+'/authority/'+name
            i=next(k for k in range(8,17) if pins[k][0]==D/'authority'/name)
            need(row['target']==dest and row['sha256']==h(i) and int(row['bytes'])==len(data[i]) and files[dest][:2]==[h(i),len(data[i])],name)
            (pr,)=[r for r in proposals if r['target_241']==dest]
            need(pr['attempt']==attempt and pr['seed']==key and pr['kind']==kind and pr['unsigned_table_sha256']==h(17) and pr['binding_sha256']==h(j),name)
            if kind!='owner':
                need(d[kind]==pr['proposed_sha256']==h(i) and b['labels'][kind+'_path']==dest,name)
            else:
                a=obj(i)
                need(all(a[k]==src[k] for k in ('scope','signed_at','owner','decision_path','decision_sha256')) and a['seed']==seed and a['attempt']==attempt and a['sign_sha256']==h(17) and a['binding']==h(j) and a['release']==d['release'],name)
                triples.append([key,h(17),row['sha256']])
                links.append(dict(attempt=attempt,seed=seed,issued_line=pos+2,owner_path=dest,owner_sha256=h(i),sign_sha256=h(17),binding_path=BASE+'/'+key+'.json',root=b['run_root'],**{k:d[k] for k in ('binding','manifest','plan','unlock','release')}))
    need(len(triples)==3 and len(files)==58,'counts')
    report='seed\tsign_sha256\towner_sha256\n'+''.join('\t'.join(x)+'\n' for x in triples)
    return report.encode('ascii'),dict(triples=triples,links=links,files=files,order=order,root=receipt['root'],parents=receipt['parents'],python=t['python'],source={k:src[k] for k in ('owner','signed_at','scope','decision_path','decision_sha256')},index_sha256=h(7),manifest_sha256=h(22))
if __name__=='__main__': sys.stdout.buffer.write(derive()[0])
