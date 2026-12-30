from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[9]
O=W.parents[4]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    p={
     "C279": [
      "cl1332_mtr_nuplan_118/exec/site241/remote/r03_full.sh",
      "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
     ],
     "C570": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/software_p.py",
      "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
     ],
     "C610": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
      "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
     ],
     "C614": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/libs241.sh",
      "11dffca118ce6d4fe8d02c2bd073f37fe6c8c8a11205f172f7c20539084b7b04"
     ],
     "C615": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/buildlibs.py",
      "728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef"
     ],
     "C621": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/origins_q.py",
      "2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc"
     ],
     "C4416": [
      "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
      "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
     ],
     "C5832": [
      "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
      "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
     ],
     "C4063": [
      "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
      "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
     ],
     "C5046": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
      "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
     ],
     "C5934": [
      "cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md",
      "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
     ],
     "C6328": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md",
      "ae59dc5afc3c4878f59e8a9e9380883c8e6c628cdee64e0d7ec38a8f3d9e9920"
     ],
     "C6324": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
      "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
     ],
     "C8927": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/project_current.txt",
      "66eb71105ad09c831be66fb98f65fe95f0cc65fef4deaea4a9f9514bb1845e8e"
     ],
     "C3206": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
      "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ],
     "C8513": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/basis_current_o.txt",
      "31ef178531ea6cc0cc3ace3ce52d1f3959d4d3420d460c99706d16f4c668956b"
     ],
     "C7165": [
      "cl_mainline_coord_resume_20261226/takeover/records/release131_29p_source/cache_build.py",
      "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
     ],
     "C411": [
      "cl131_post_seed2_tools/tools/cl131/native_rows.py",
      "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
     ],
     "C412": [
      "cl131_post_seed2_tools/tools/cl131/ledger.py",
      "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
     ],
     "C413": [
      "cl131_post_seed2_tools/tools/cl131/semantics.py",
      "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
     ],
     "C414": [
      "cl131_post_seed2_tools/tools/cl131/model_adapter.py",
      "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
     ],
     "C7175": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md",
      "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
     ],
     "C8821": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
      "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
     ],
     "C8518": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/accept_current_o.py",
      "66a52aa9d51c1cb86b82da34d053af3948751f5bcbddd4818b4ee78c4a0c1e5a"
     ],
     "C8916": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/accept_link06.py",
      "c6ff99492f97600feaf959b4c3883d090c9e40ccdb4288eb7cad4b8b6abfe44f"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C6513": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
      "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
     ]
    }
    blobs={}
    for k,(n,h) in p.items():
        b=pin(T/n,h)
        blobs[k]=b
        lines=b.decode('utf-8-sig').splitlines()
        for i,line in enumerate(lines,1):
            if k=='C7175' and (' | sha | ' in line and re.search(r'\\cl131\\|\\MODULES_29P|\\SHA256SUMS|\\cl149',line,re.I)):log(k,i,line)
            elif k in ('C570','C621','C5046','C5820','C8916','C8518','C3206','C8821'):log(k,i,line)
            elif k in ('C4416','C279','C610','C614','C615') and i<=56:log(k,i,line)
            elif k in ('C5934','C6328','C6324','C8927','C8513','C6513') and re.search(r'149|cl131|h5py|CPython|Python|独立|版本',line,re.I) and not line.startswith('SUPERSEDED'):log(k,i,line[:1400])
    old=json.loads(blobs['C8928'])
    h=blobs['C4416'].decode('utf8').splitlines()
    eq('NumPy document',old['documents']['numpy'],sha(blobs['C4416']))
    eq('alias',old['alias'],h[17].split("'")[1])
    for i,item in [(19,old['runtime']['python']),(45,old['runtime']['modules']['numpy']),(46,old['native']['numpy._core._multiarray_umath'])]:
        eq('original anchor '+str(i),[item['sha256']],re.findall('[a-f0-9]{64}',h[i-1]))
    log('source table roles',old['documents'])
    log('table flat A names',len(blobs['C5820'].splitlines()),'gate production name matches',[x for x in blobs['C5820'].splitlines() if x.split()[-1].split(b'/')[-1]==b'cl149_gate.py'])
    log('bound',len(p),'expected scoped local software, reference templates and prior reviews')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
