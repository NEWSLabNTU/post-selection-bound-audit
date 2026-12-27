from pathlib import Path
import sys,hashlib,json,base64,re
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
for host,seeds in [('241',['06']),('139',['07','08'])]:
 def checked(name):
    raw=(D/(name+'_'+host+'.out')).read_bytes()
    ref=json.loads((D/(name+'_'+host+'.json')).read_bytes())
    assert ref['rc']==0 and sha(raw)==ref['stdout']
    return raw.decode().splitlines()
 inv=[x for x in checked('deps1') if re.fullmatch('[0-9a-f]{64}  /[^ ]+',x)]
 assert len(inv)==(196 if host=='241' else 197)
 assert all(x.endswith(' OK') for x in checked('site1') if x.startswith('CHECK '))
 assert len([x for x in checked('site1') if x.endswith('MISSING 0 []')])==2*len(seeds)
 payload={n:(D/n).read_bytes() for n in ['pair44.py','summary44.py','run44.sh']+['roots'+s+'.json' for s in seeds]}
 for name,b in payload.items():
    if name.endswith('.py'):compile(b,name,'exec')
 for seed in seeds:
    cfg=json.loads(payload['roots'+seed+'.json'])
    for phase in ['formal','certificate']:
        for name,h in cfg[phase]['pins'].items():
            assert 'CHECK '+seed+' '+phase+' '+name+' '+h+' OK' in checked('site1')
            inv.append(h+'  '+cfg[phase]['root']+'/'+name)
 target='/home/thsxw/cl1244_mtr_pair_v1'
 out=['#!/bin/bash','set -euC','umask 077','date -Is','test ! -e '+target,'mkdir -m700 '+target,'cd '+target]
 payload['inputs.sha256']=('\n'.join(inv+[sha(b)+'  '+n for n,b in payload.items()])+'\n').encode()
 with (D/('deployment_'+host+'.txt')).open('xb') as f:f.write(payload['inputs.sha256'])
 for n,b in payload.items():
    out.extend(["base64 -d > "+n+" <<'END64'",base64.encodebytes(b).decode().strip(),'END64',"echo '"+sha(b)+"  "+n+"'|/usr/bin/sha256sum -c -"])
 out.extend(['/usr/bin/sha256sum -c inputs.sha256 > placement.txt','wc -l placement.txt','tmux new-session -d -s mtr_cl1244_cpu_v1 -c '+target+' "/bin/bash run44.sh '+host+' > run.log 2>&1"','echo STARTED','date -Is'])
 with (D/('stage_'+host+'.sh')).open('xb') as f:f.write(('\n'.join(out)+'\n').encode())
 for tag,c in [('status','tail -n 9 run.log\nif [ -f EXIT.txt ]; then cat EXIT.txt; fi'),('read','test -f EXIT.txt\ncat EXIT.txt\nfor s in '+' '.join(seeds)+';do cat results$s.sha256; echo OPEN$s; cat summary$s.tsv; echo CLOSE$s;done')]:
    with (D/(tag+'_'+host+'.sh')).open('xb') as f:f.write(('set -eu\ndate -Is\ncd '+target+'\n'+c+'\n').encode())
