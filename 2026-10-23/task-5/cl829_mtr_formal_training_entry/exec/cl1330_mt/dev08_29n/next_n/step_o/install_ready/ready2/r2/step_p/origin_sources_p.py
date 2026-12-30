from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

import ast,re
null = None
pins={"17":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"22":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],"23":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"170":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"171":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"172":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],"198":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\access_io.py","62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e"],"202":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py","efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"],"208":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py","8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"],"277":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\ORIGIN_REQUEST_N.json","4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"],"410":["cl131_post_seed2_tools\\tools\\cl131\\cache_build.py","fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"],"411":["cl131_post_seed2_tools\\tools\\cl131\\native_rows.py","a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"],"412":["cl131_post_seed2_tools\\tools\\cl131\\ledger.py","45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"],"413":["cl131_post_seed2_tools\\tools\\cl131\\semantics.py","ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"],"414":["cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py","24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"],"525":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_PLAN_29P.txt","00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"],"540":["cl131_post_seed2_tools\\REPORT_CL131_A.md",null],"541":["cl131_post_seed2_tools\\REPORT_CL131_B.md",null],"542":["cl131_post_seed2_tools\\SHA256SUMS_CL131_B.txt",null],"5820":["cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt","ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"],"5821":["cl131_post_seed2_tools\\tools\\cl131\\__init__.py","989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"],"5822":["cl131_post_seed2_tools\\tools\\cl131\\common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],"5823":["cl131_post_seed2_tools\\tools\\cl131\\scoring.py","3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"],"5832":["cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt","6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"],"5878":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md","74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"]}
self_check()
r=read(525).decode('utf-8-sig').splitlines()
for i in (540,541,5820,542):
    p=Path(pins[str(i)][0])
    print('C%d exact named administrative file'%i,str(p),'observed exists=',p.is_file(),'expected=inventory only')
    if not p.is_file():
        print('exact missing name',str(p),'Get-ChildItem -LiteralPath',str(p.parent),'-Filter',p.name,'-File')
        continue
    b=read(i) if i==5820 else p.read_bytes()
    print('C%d'%i,'unmodified bytes SHA',sha(b),'source',str(p))
    lines=b.decode('utf-8-sig').splitlines()
    print('record lines',len(lines))
    for n,line in enumerate(lines,1):
        if i in (5820,542):
            keep=re.search(r'(?i)(cl131/(?:__init__|cache_build|native_rows|scoring|ledger|common|model_adapter|semantics)\.py|cl149_gate\.py|CL13[13][_.\-]|\.tar(?:\.gz)?$|\.zip$|\.patch$|\.diff$)',line)
        else:
            keep=re.search(r'(?i)(\bcache_build(?:\.py)?\b|cl149_gate|CL133|SHA256SUMS|release|\.tar(?:\.gz)?\b|\.zip\b|\.patch\b|archive|distribution|source (?:version|tree)|source.files|software|synchroniz|copied|COPY|packaged|deploy|upload|revision|修订|发布|打包|变更|部署|归档|修复|更新|版本)',line)
        if keep:
            print('C%d L%d'%(i,n),line[:1100])
for i in (5821,5822,5823,410,411,412,413,414):
    f=Path(pins[str(i)][0])
    if i==410:
        blob=f.read_bytes()
        first=next(l.split('| observed ',1)[1].split()[0] for l in r if l.startswith('C410 sha '))
        print('Preserved A mismatch, no acceptance or new expected value',next(l for l in r if l.startswith('C410 sha ')))
        eq('diagnostic object unchanged since refusal ONLY',sha(blob),first)
    else:
        blob=read(i)
    node=ast.parse(blob)
    print('ordinary code C%d'%i,f)
    for part in node.body:
        if isinstance(part,(ast.ImportFrom,ast.Import)):
            print('C%d import L%d'%(i,part.lineno),ast.unparse(part))
        if isinstance(part,(ast.FunctionDef,ast.ClassDef)) and i in (410,5823):
            print('C%d defines'%i,part.name,part.lineno,part.end_lineno)
    for x in ast.walk(node):
        if isinstance(x,ast.Attribute) and isinstance(x.value,ast.Name) and x.value.id in ('NR','CB','L','S'):
            print('C%d use L%d'%(i,x.lineno),ast.unparse(x))
for i in (17,22,23,170,171,172,198,202,208):
    for n,l in enumerate(read(i).decode('utf-8-sig').splitlines(),1):
        if re.search(r'\b(?:CB\.|NR\.|cl149_gate|cl131\.|H5Truth|gate\.(?:rehearse|wid_of|run_gate))',l):
            print('C%d L%d'%(i,n),l.strip())
for i in (5878,5832,277):
    for n,l in enumerate(read(i).decode('utf-8-sig').splitlines(),1):
        if re.search(r'(?:CL133|INDEPENDENT_LOCAL_3 |cache_build\.py|CL131_A|CL131_B|^1\. P06|cl149_gate\.py)',l):
            print('C%d L%d'%(i,n),l[:700])
self_check()
print('END OF RAW SOURCE INVENTORY. No release or acceptance.')
