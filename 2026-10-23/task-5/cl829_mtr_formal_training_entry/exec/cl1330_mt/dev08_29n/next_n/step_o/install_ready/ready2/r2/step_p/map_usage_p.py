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
from pathlib import PurePosixPath
pins={"17":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"22":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],"23":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"82":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],"148":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\HANDOFF_08_N.md","0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"],"170":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"171":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"172":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],"198":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\access_io.py","62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e"],"199":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\boundary08.py","7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902"],"201":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py","971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"],"202":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py","efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"],"204":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\mtr_binding.py","af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447"],"207":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],"208":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py","8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"],"275":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py","99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"],"277":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\ORIGIN_REQUEST_N.json","4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"],"280":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\rehearse_mtr.py","f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"],"304":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\join_once.py","ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4"],"310":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CONTACT_BINDING_08.json","7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e"],"411":["cl131_post_seed2_tools\\tools\\cl131\\native_rows.py","a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"],"412":["cl131_post_seed2_tools\\tools\\cl131\\ledger.py","45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"],"413":["cl131_post_seed2_tools\\tools\\cl131\\semantics.py","ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"],"414":["cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py","24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"],"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"525":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\CLAIMS_PLAN_29P.txt","00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"],"540":["cl131_post_seed2_tools\\REPORT_CL131_A.md","5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8"],"541":["cl131_post_seed2_tools\\REPORT_CL131_B.md","6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b"],"542":["cl131_post_seed2_tools\\SHA256SUMS_CL131_B.txt","4a24c4bf8e427a78bc1ea89b47e1873968ffbc0637176d2f4e41b189ecda3007"],"545":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\records\\origin_sources_p.txt","3da4a71a983d26e82c73506c1553766f913e68c6728a4c90b23322dd1cfed4a1"],"5820":["cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt","ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"],"5821":["cl131_post_seed2_tools\\tools\\cl131\\__init__.py","989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"],"5822":["cl131_post_seed2_tools\\tools\\cl131\\common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],"5823":["cl131_post_seed2_tools\\tools\\cl131\\scoring.py","3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"],"5832":["cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt","6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"],"5878":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md","74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"],"7073":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\CLAIMS_SIGNATURE_A_NUPLAN_2.txt","bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"]}
self_check()
def get(i):return read(i).decode('utf-8-sig')
cache={}
def txt(i):
    if i not in cache:cache[i]=get(i)
    return cache[i]
def cut(i,terms):
    for n,l in enumerate(txt(i).splitlines(),1):
        if re.search(terms,l,re.I):
            print('C%d L%d'%(i,n),l[:580])


def host(ctx):
    return ','.join([n.name for n in ctx if isinstance(n,(ast.ClassDef,ast.FunctionDef))]) or 'module'


def walk(i,n,ctx=()):
    if isinstance(n,(ast.Import,ast.ImportFrom)) and not ctx:
        print('C%d direct L%d'%(i,n.lineno),ast.unparse(n))
    if isinstance(n,ast.Call):
        x=ast.unparse(n.func)
        if x in ('Reader','super','open_access','gate.CB.read_manifest','CB.cache_index','CB.load_window',
                 'check_split','gate.rehearse','gate.run_gate','H5Truth','getattr','exec','eval','__import__',
                 'importlib.import_module') or 'super()' in x or 'H5Truth.' in x:
            print('C%d call L%d'%(i,n.lineno),host(ctx),x)
    if isinstance(n,ast.ClassDef) and n.name in ('H5Truth','Reader','F3Reader'):
        print('C%d class L%d'%(i,n.lineno),n.name, [ast.unparse(x) for x in n.bases])
        for s in n.body:
            if isinstance(s,ast.FunctionDef) and s.name in ('get','__init__'):
                print('C%d method L%d-%d'%(i,s.lineno,s.end_lineno),ast.unparse(s))
    for child in ast.iter_child_nodes(n):walk(i,child,ctx+(n,))


def table(i):
    m={}
    for line in txt(i).splitlines():
        if not line.strip():continue
        v,p=line.split(None,1)
        m.setdefault(str(PurePosixPath(p)),[]).append(v)
    return m
A,B=table(5820),table(542)
print('manifest item counts inventory',len(A),len(B))
for title,i,meta in [('A',540,A),('B',541,B)]:
    eq('report '+title+' bytes against corresponding release',
       sha(Path(pins[str(i)][0]).read_bytes()),meta['REPORT_CL131_'+title+'.md'][0])
for p in ('tools/cl131/cache_build.py','tools/cl131/scoring.py','tools/cl131/common.py',
          'tools/cl131/__init__.py','phase_b/deploy.tar','phase_b/deploy_241.tar','phase_b/deploy_b8.tar'):
    print('manifest named tuple',p,'A',A.get(p),'B',B.get(p))
refusal=next(l for l in txt(525).splitlines() if l.startswith('C410 sha '))
want=refusal.split(' expected ')[1].split()[0]
observed=refusal.split('| observed ')[1].split()[0]
eq('preserved intended version',A['tools/cl131/cache_build.py'],[want])
for label,tab in [('A',A),('B',B)]:
    for role,ver in [('refused observation',observed),('A anchor',want)]:
        print(label,'entries matching '+role,[p for p,versions in tab.items() if ver in versions])
    print(label,'gate candidates',[p for p in tab if PurePosixPath(p).name=='cl149_gate.py'])
cut(540,r'cache_build\.py|SHA256SUMS_CL131_A|\.tar\b')
cut(541,r'^.*(?:deploy(?:_241|_b8)?\.tar|18/18|SHA256SUMS_CL131_B|CL133 STEP1)')
cut(542,r'(?i)(?:deploy.*\.tar$|tools/cl131/|CL133|[Ss][Hh][Aa]256[Ss][Uu][Mm][Ss]|[Pp]ackage|[Mm]anifest|\.diff$|\.patch$|\.zip$)')
cut(545,r'^C410 (?:defines|import) ')
for i in (5821,5822,5823,411,412,413,414,17,22,23,170,171,172,198,202,208):
    walk(i,ast.parse(txt(i)))
for i in (5878,5832,277,275,304,310,82,148,201,207,280,199,204):
    cut(i,r'CL133\b|CL131[_/](?:A|B|cache_build)|\bdeploy_241\.tar\b|[A-Za-z0-9_]*cache_build\.py|SHA256SUMS_CL131|cl149_gate\.py|gate_source|def (?:project|observed_mapping|pre_match|metadata_only)|PLAN_SHA *=|inputs\[.a1.\]|registered_count *=|^\s+prov =|^ *lookup\.|^ *require\(lookup|^ *groups\[meta|^C[125]\s')
cut(501,r'^C(?:7061|7072|7073) \|')
cut(7073,r'^draft sha256 after fill: |^RESULT:')
self_check()
print('END STATIC NOTES ONLY')
