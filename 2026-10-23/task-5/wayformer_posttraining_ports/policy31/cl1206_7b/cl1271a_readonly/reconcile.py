"""Reconcile the captured #9400 precheck on PC."""
import json
from derive import need,sha,read,rows,Z,BASE
raw=read(Z/'route.txt','ba71f31f0dbde7cd021e751b5343027457b1693e50f1c0e9aa2b0fe04a01f788')
lines=raw.decode().strip().splitlines()
need(lines[-1]=='[ssh_log] #9400 host=10.4.42.241 rc=0' and not (Z/'stderr.txt').read_bytes(),'route')
cfg=json.loads(read(Z/'PINS.json','f55317469da08986ea3654292a3b71bb3cd2817d282927517e3175fbf25160af'))
args=read(Z/'ARGUMENTS.tsv','0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2')
t=json.loads(read(Z.parent/'cl1258_place/sign.json',cfg['files'][BASE+'/sign.json'][0]))
events=[dict(json.loads(v),line=i) for i,v in enumerate(lines[:-1],1) if v.strip()]
def of(key):return [e for e in events if e['event']==key]
def emit(name,b):
    with (Z/name).open('xb') as f:f.write(b)
    print(name,sha(b))
need([list(r.values()) for r in rows(args)]==cfg['triples']==events[0]['triples']==[e['args'] for e in of('args')],'arguments')
need([e['link'] for e in of('binding')]==cfg['links'] and all(e['manifest']==cfg['manifest_sha256'] and e['code_count']==43 and e['approval'] for e in of('binding')),'bindings')
need([e['ordered'] for e in of('packages')]==[t['packages']]*3,'packages')
need([[e[k] for k in ('executable','version','digest')] for e in of('interpreter')]==[t['python']]*3,'python')
need([e['empty'] for e in of('runs_empty')]==[True,True] and events[-1]['event']=='complete' and not events[-1]['launch'],'completion')
out=['seed\tat\tline\tpath\tpinned_sha256\tobserved_sha256\tsize\tdev\tinode\tmode\tstatus']
checks=[]
for start,end in zip(of('args'),of('binding')):
    key=start['args'][0]
    group=[e for e in of('file') if start['line']<e['line']<end['line']]
    names={e['path']:e['sha256'] for e in group}
    m=sha(''.join(names[BASE+'/code/'+n]+'  '+n+'\n' for n in cfg['order']).encode())
    need(m==end['manifest'],key)
    for e in group:
        p=e['path']; pin=cfg['files'][p]
        need([e[k] for k in ('sha256','size','dev','inode')]==pin and e['mode']=='0600',p)
        out.append('\t'.join(map(str,[key,e['at'],e['line'],p,pin[0],e['sha256'],e['size'],e['dev'],e['inode'],e['mode'],'MATCH'])))
    checks.append(dict(**end['link'],at=end['at'],first_line=start['line'],last_line=end['line'],code=43,packages=len(t['packages']),manifest_observed=m,result='MATCH'))
need({e['path'] for e in of('file')}==set(cfg['files']),'coverage')
files=('\n'.join(out)+'\n').encode()
summary=dict(CL='CL1271A',host=events[0]['name'],route=9400,rc=0,start=events[0]['at'],end=events[-1]['at'],flags=events[0]['flags'],python=of('interpreter')[0],packages_lines=[e['line'] for e in of('packages')],directories=of('directory'),empty=of('runs_empty'),unique_files=len(cfg['files']),file_observations=len(out)-1,checks=checks,route_sha256=sha(raw),argument_sha256=sha(args),files_sha256=sha(files),launch_authorized=False)
emit('LIVE_FILES.tsv',files)
emit('FINDINGS.json',(json.dumps(summary,indent=2)+'\n').encode())
print([(r['seed'],r['first_line'],r['last_line']) for r in checks],len(out)-1,summary['packages_lines'])
