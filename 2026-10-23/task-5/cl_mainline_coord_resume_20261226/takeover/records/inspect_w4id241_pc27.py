# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"19":["cl1329_keyan11\\b2_1226\\b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],"25":["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"],"1808":["cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],"1809":["cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\CLAIMS_STEP1_WOMD_R5_20261226.txt","783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b"],"1920":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md","130114aba0bf143a6da3e96c45cea22293b49af8b0803968f5d522f8f6ed7445"],"1921":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.txt","59542b74a661f0f2397a56abb2a6d22410b65604939c9e601cdbc10ff3434636"],"1924":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_WOMD_IDENTITY_241_20261227.json","080f1740c6068cc827719a9fd4e2393820120b07aa7b16beb1525201be14e2db"],"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1930":["cl_mainline_coord_resume_20261226\\takeover\\PREP_WOMD_FIRST_ID_241_20261227.md","1ef4ca4fc18c7b98cefce59a918c163a22f4e6d7f1f1d1b19784e600cb867106"],"1931":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_WOMD_FIRST_ID_241_20261227.txt","bf77a18b00d9e2b874d374cd5c6ea2eb18bbd4aa458b5cc41f7c41ff9886ed12"],"1932":["cl_mainline_coord_resume_20261226\\takeover\\records\\id241_prepare_sent27.json","e8ec1d140877344ab067e25d48800b3e96ac1eed574019fec631015e05cfea76"],"1933":["cl_mainline_coord_resume_20261226\\takeover\\records\\custody_role241_27.json","88a30e5baa62942000b37185891720b9346db452bb8a6c3a09a677bebddb9f06"],"1934":["cl_mainline_operations_20261222\\DENSE_FOUR_ISSUE_20261222_r3.md","39d81b837c55532952d9324467adae14c6a81d161bc7e9bbca4097f14406d38e"],"1935":["cl_mainline_operations_20261222\\CLAIMS_DENSE_FOUR_ISSUE_20261222_r3.txt","baafc251841aed52998e633fd49f2fd025ed2618d518c81d75b525596cb4253d"],"1936":["cl_mainline_coord_resume_20261226\\takeover\\W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.md","f6367bcf92e477f84e88f068ca933e1ce6bf084b1aef1be9a5c5264f52ce5ebe"],"1937":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.txt","3575fbdc843f689f51b9c3452d562061beb61b4819d08e00e5d6ec0662c8089b"],"1938":["cl_mainline_coord_resume_20261226\\takeover\\records\\id241_dense_sent27.json","4c868087b06ded6b3571cadf71658103bf0835d6d85ae3cd8cad75a33a475208"],"1940":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\request_w4id01.sh","23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e"],"1941":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\admin_w4id01.py","6dcdec4837fe24c8ffb8d6b93be6e18206c3ca3bf04763c7e7bf03edb23533bd"],"1942":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\records\\admin_w4id01.txt","d3e11b8b6ea695c6937e358a356138e148995dcc6a5fff629dd2f985d01a901e"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)
import ast
for j in (1930,1934,1936,1808,1920):rc(j)
for j,t in [(1932,'01a279ce-2ada-7b43-a86a-dfd5b1985e6f'),(1938,'01a2747b-aabd-7103-94aa-b78314d8e14e')]:
    z=json.loads(buf[j])
    check('original role',json.loads(z['sent'][0]['text'])['threadId'],t)
    check('authority',z['dispatch'],pins[str(j-2)])
    check('receipt',z['receipt'],pins[str(j-1)])
check('historical custody thread',json.loads(buf[1933])['thread'],'01a2747b-aabd-7103-94aa-b78314d8e14e')
check('no CR',b'\r' in buf[1940],False)
s=lines(1940)
check('first command',s[0],'nvidia-smi --help >/dev/null 2>&1 || exit 71')
check('end',s[-1],'W4ID_PY')
tree=ast.parse('\n'.join(s[4:-1]))
values={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)}
check('id',values['ORDER'],'W4ID241_1227_01')
paths=values['TARGETS']
check('sequence',[r[0] for r in paths],['A1','A2','A3','A4','A5','AC','N1','N2','N3'])
aroot='/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/'
ndp='/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
tail='/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298'
mark(19,114,tail)
mark(19,115,ndp)
mark(19,117,aroot+'cl298')
for (k,path,h),name in zip(paths[:2],['entry.py','environment.py']):
    check(k+' route',path,aroot+'womdr/'+name)
    for n in (112,114,116,118):
        item=next(l for l in lines(1942) if l.startswith('C09 '+str(n)+' paths '))
        check(k+' administrative path and sha '+str(n),path in item and h in item,True)
for (k,path,h),name,loc in zip(paths[2:],['features','cl240_core','cl243_core','cl298_core','cl240_core','cl243_core','cl259_core'],[124,122,118,0,120,118,119]):
    base=aroot+'cl298' if k.startswith('A') else ndp+tail
    check(k+' route',path,base+'/'+name+'.py')
    if loc:mark(19,loc,h)
    else:check('local reference only',h,pins['25'][1])
for j,t in [(32,'follow_symlinks=False'),(36,'os.O_NOFOLLOW'),(63,'st_nlink == 1'),(65,'os.O_RDONLY'),(67,'os.fstat(fd)'),(78,'stamp(info(parent, leaf))'),(81,'DIFFERENT'),(91,'print(ORDER, tag, state'),(95,"'HOLD'"),(97,"'END'")]:mark(1940,j,t)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
