from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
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
    import ast
    files={
     "C7012": [
      "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
      "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
     ],
     "C7013": [
      "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
      "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
     ],
     "C7014": [
      "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
      "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
     ],
     "C7830": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/raw_native.txt",
      "4fe7ccad363bb289d1a30c7873ea6c90086e45f5ef6e32ae9d99652f65fcc906"
     ],
     "C7831": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/accept_paths_iso.txt",
      "69d3613bc54e1995545c49e8711122fd0598973eac5aeeb9b6fdbf09390b0e2f"
     ],
     "C7832": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/PLAN_ENV_29Q4.md",
      "b35198cf7f59678d964d648be0022530ad0a34112eafb84c77dc072b4e55d63f"
     ],
     "C7833": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/CLAIMS_PLAN_ENV_29Q4.txt",
      "1e2681419d6817689f7d02e74ae59aa8952d4da2178c6a52227b215002f1c405"
     ],
     "C7834": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/accept_paths_iso.py",
      "4a992f8b43553c42ba3f750e2f31c96dd5ee151bd4504186e2967089b8fe931d"
     ],
     "C7835": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/link06_q4.py",
      "b16384d3cf33bbef7d4f18c772c9708ef9aeb26e3dca4bb79fcf7f7d627cd382"
     ],
     "C7814": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md",
      "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
     ],
     "C7815": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt",
      "c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"
     ],
     "C7816": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/HANDOFF_FIX_5.md",
      "b9269b3a4815ae6f8cce603b307335a95345222aa34797365dd699f3bc1922ba"
     ],
     "C7817": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_FIX_5.txt",
      "f46ee77b48c0feb7dd51457cc6be34ce33f61756c6ea053e597166c1bd05a3f1"
     ],
     "C7818": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/software_5.py",
      "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
     ],
     "C7668": [
      "cl_mainline_coord_resume_20261226/takeover/P06_RELEASE_ISOLATED_29Q4.md",
      "b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38"
     ],
     "C7669": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt",
      "2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2"
     ],
     "C7015": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
      "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
     ],
     "C6604": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/ENTRY_CONTACT_5.json",
      "223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137"
     ],
     "C6600": [
      "cl_mainline_coord_resume_20261226/takeover/P06_LINK_29Q6.md",
      "d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520"
     ],
     "C6601": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LINK_29Q6.txt",
      "00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9"
     ],
     "C9814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py",
      "a0f8636851eeb88217120ada228e99c394478c45b9ae0247918a83865d595bf6"
     ],
     "C9831": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/terminal_accept_paths_iso.txt",
      "e9eaa1c08e4e49928100210cff25e8e153750e9e0aa65ab8adce23c2955156ab"
     ],
     "C9832": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/raw_native.py",
      "a76a642a50d5b779bd0584143b9b7a3fb9001df42e710e7df33c497933fbd521"
     ],
     "C8114": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/receive_install.txt",
      "ebe3e821341738bf416f032c73812a9cd45e39569acd4df58cc8983165e3b348"
     ],
     "C8117": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stdout.txt",
      "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
     ],
     "C8175": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/raw_c8129.txt",
      "ed181f2154ba39a714bf7341937f391fbe358011542e593930bd1fb71aff2c07"
     ],
     "C8172": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/CLAIMS_HANDOFF_INSTALL_118_29Q5.txt",
      "89cef6fcb50cc6bed9a4b4dc5233f02ca466a5c55d3928988891eaa40849637f"
     ],
     "C8105": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/before_install.txt",
      "c2d7c10535ec08c4b2b6855de61bf48442d967e19907a6bf2e979e444bcf45fb"
     ],
     "C9834": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/scan_iso.py",
      "21792cdddcff9c439a50534fb81870d74053f098ece3079d663c5b56b746b25b"
     ],
     "C9835": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/scan_iso.txt",
      "bfea20edcf578c01b794f1ab4859ef816328ddfea28eebf70ea82276591b95d8"
     ],
     "C9837": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/lex_iso.txt",
      "bc90be55cf07c1a0a966004726a8cf8a636bea33ae3ab13c6c0bf72199115756"
     ]
    }
    data={k:pin(T/n,h).decode('utf-8-sig') for k,(n,h) in files.items()}
    src={r.split(' | ')[0]:r for r in data['C6600'].splitlines() if ' | sha | ' in r}
    keys=["C7012","C7013","C7014","C7830","C7831","C7832","C7833","C7834","C7835","C7814","C7815","C7816","C7817","C7818","C7668","C7669","C7015","C6604"]
    eq('scope claims for item 1 and common',len(keys),18)
    for k in keys:
        tag='C7819' if k=='C6604' else k
        n,h=files[k]
        eq('order '+tag,src[tag].replace(chr(92),'/'),f'{tag} | sha | T5/{n} | {h}')
    for a,b in (('C6600','C6601'),('C7832','C7833'),('C7814','C7815'),('C7816','C7817'),('C7668','C7669')):
        rows=data[b].splitlines()
        eq(b+' last',rows[-1],'RESULT: PASS')
        eq(b+' recorded source',rows[1].split()[-1],files[a][1])
    f=data['C7831'].splitlines()
    eq('first stop',f[109],'ValueError: native object')
    for i in (195,196):
        line=data['C7830'].splitlines()[i-1]
        log('DIAG',i,line)
    eq('original test sha unchanged',f[-1].split()[-1],files['C7834'][1])
    ast4=ast.parse(data['C7834'])
    d_bad=next(ast.literal_eval(x.value) for x in ast.walk(ast4) if isinstance(x,ast.Assign) and any(getattr(t,'id',None)=='bads' for t in x.targets))
    for group in 'ABCD':
        log('CASESET',group,[(typ,sum(s.startswith(typ+' '+group+'.') for s in f)) for typ in ('POS','NEG')])
    log('ORIGINAL',len(d_bad),sorted(d_bad))
    for k in ('C7814','C7816','C6604','C8114','C8175'):
        for i,r in enumerate(data[k].splitlines(),1):
            if r.startswith('```claims') or r.startswith('SUPERSEDED-OK'):break
            if k=='C8114' and not any(a in r for a in ['ssh return','stdout','12867','stderr','exit']):continue
            if k=='C8175' and not any(a in r for a in ['before_install.txt 2 ','before_install.txt 5 ','failed','REFUSE']):continue
            log(k,i,r)
    for i,r in enumerate(data['C7818'].splitlines(),1):log('SW',i,r)
    log('SUMMARY',len(keys),'order refs',len(files),'pinned artifacts')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
