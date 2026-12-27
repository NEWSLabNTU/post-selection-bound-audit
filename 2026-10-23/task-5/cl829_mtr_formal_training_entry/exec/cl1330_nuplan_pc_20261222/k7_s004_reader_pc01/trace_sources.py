"""PC source excerpts from the pinned original 118 software only. No imports from payload."""
from pathlib import Path
import io,base64,hashlib,json,tarfile
D=Path(__file__).resolve().parent
E=D.parents[1]
T=E.parents[1]
def checked(label,data,expected):
    got=hashlib.sha256(data).hexdigest()
    print(label,'expected',expected,'observed',got)
    if got!=expected:raise ValueError(label)
    return data
case=json.loads(checked('CASE',(T/'cl1330_keyan10/mt/nuplan07_case/CASE.json').read_bytes(),'963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9'))
old=(E/'eval_4090_118_20261212/remote/deploy_118_c1.sh').read_text(encoding='utf8')
b=base64.b64decode(old.split("tree.tar\" <<'B64'\n")[1].split("\nB64")[0])
checked('tree',b,'738d36ab2dd68c41d9dd8a03da92b5f09deec0d611ad2bd5320f2ea3877d4c1c')
with tarfile.open(fileobj=io.BytesIO(b),mode='r:') as tar:
    listed=checked('manifest',tar.extractfile('MANIFEST.sha256').read(),'40a93b90182634f1fb5d32b0fadd97e11a7f4bfc9b79489b910f4e05f0310f37')
    pins={p:h for h,p in (r.split('  ',1) for r in listed.decode().splitlines()) if p.endswith('.py')}
    for key in ('label_free_entry/work/editor.py','label_free_entry/throughput/entry_tp.py','cl131_post_seed2_tools/tools/cl131/common.py'):
        p=case['preinstalled'][case['home']+'/tree/'+key]
        data=checked(key,tar.extractfile(key).read(),p)
        if pins[key]!=p:raise ValueError(key)
        show=False
        for n,line in enumerate(data.decode().splitlines(),1):
            if line.startswith('def '):
                show=line.split('(')[0][4:] in ('n_valid','enumerate_actions','tensor_digest','shard_key','sha256_bytes')
            if show or (key.endswith('/entry_tp.py') and any(t in line for t in ('from cl131.common','shard_key)','import editor','nv = editor.n_valid','slot_ids','cand_ids','len(ids)','nv != 32'))):
                print(n,line)
for name,path,h,regions in [('producer',D.parent/'resource07/ledger_4090_s07_pc.py',case['deploy']['prod_r1/tools/ledger_4090_s07_pc.py'],[(131,142),(258,259),(267,268),(271,279)]),
                            ('request',D/'request.sh','908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450',[(223,233),(277,282)])]:
    lines=checked(name,path.read_bytes(),h).decode().splitlines()
    for first,last in regions:
        for i in range(first,last+1):print(i,lines[i-1])
