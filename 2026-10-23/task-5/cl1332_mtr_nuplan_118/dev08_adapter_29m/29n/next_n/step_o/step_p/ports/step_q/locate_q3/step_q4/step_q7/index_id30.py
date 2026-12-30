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
    from datetime import datetime,timedelta
    from collections import Counter
    p={
     "C3216": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/prep_r2149.txt",
      "696364a62b7c21e9026dfcafb7d4b6a959e9054388cbc0d05e1364114096c9ea"
     ],
     "C3226": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/receive_149a.txt",
      "5ae8cdca241cf8052caedbb6088ae0920d2a040992eab9d64cd35a4cc2589bda"
     ],
     "C3227": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12874_10.4.42.241/meta.json",
      "de34b829e43d88e854c6ba1c388cc1244f7c944adca1e04036d3501c5a64dfde"
     ],
     "C3423": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/zero_id30r2.txt",
      "f616aba093133ca53058d7b3f55847002200661291ef71bb8a47f2e7ac4f2519"
     ],
     "C3428": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/rc_id30.txt",
      "b217387d0e6908323416b6cb05671182a3fed9cb2fa48f7aaa75afbf15145832"
     ],
     "C3429": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json",
      "0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"
     ],
     "C3431": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt",
      "f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"
     ],
     "C4849": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7_r2.txt",
      "9fe114cab842d10c3428d6dc5e5df70adb5d1914bbb16dda88a42bac01255cf8"
     ],
     "C4843": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/PLAN_ID7_r2.md",
      "dbb9bad8a76b0d38431c331c2d80a43ea2b37893d5eab4088e8c73b5dc80c67e"
     ],
     "C4844": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_PLAN_ID7_r2.txt",
      "7053a4bd5b12ab43e4c028f3aa662480c534f490367b37cb9f3d0d3d6f237939"
     ],
     "C4811": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
      "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
     ],
     "C4842": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7_r2.py",
      "f462eec3dc7fe8e33b4e8221ebbc1c5bc75331a2bdfd05e2e1e0a0ce5ef9da0b"
     ],
     "C4810": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
      "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
     ],
     "C4809": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh",
      "3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"
     ],
     "C3407": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/first.json",
      "4d4e1ba7faf9e67c90158ec7bd036fe6775347547904ee6056ebc89032a776e1"
     ],
     "C3408": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/diag_key.js",
      "9bc7612b48115d48fa299d49c36d84d602146d0e83b7574d32f67e1bae4a722a"
     ],
     "C3409": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/diag_key.txt",
      "bdf6d8d7d8a9a807c66ace9183044e8481750d1db59311a3f51182917a5402fd"
     ],
     "C3412": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/lookup_r2.js",
      "e160b3e5d67fc3e7d768fa1c873370bc8386f1e266b5a81db42f2db26c1693b6"
     ],
     "C3413": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/lookup_r2.txt",
      "1e49e815555f02846f1abf5615db25002877353d5e39280781c326bc8fc6fd6c"
     ]
    }
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    for k in ('C3216','C3226','C3423','C3428','C4849'):
        eq(k+' result',f[k].decode().splitlines()[-1],'RESULT: PASS')
    m=json.loads(f['C3227'])
    m2=json.loads(f['C3429'])
    # Render the allocation windows from the original handover, alongside the original script's stricter closing time.
    for doc,mv,marker in [('C3216',m,'33771'),('C3423',m,'33887'),('C3423',m2,'33887')]:
        parts=next(x.split() for x in f[doc].decode().splitlines() if x.startswith('HANDOFF '+marker+' '))
        a=datetime.fromisoformat(parts[2].replace('Z','+00:00')).astimezone(datetime.fromisoformat(mv['start']).tzinfo)
        b=a+timedelta(hours=1)
        log('SLOT',marker,'received',mv['n'],mv['start'],mv['end'],'assigned',a.isoformat(),b.isoformat())
        eq('renewed '+marker+' #'+str(mv['n']),a<=datetime.fromisoformat(mv['start'])<=datetime.fromisoformat(mv['end'])<b,True)
    eq('serial handoff',datetime.fromisoformat(m['end'])<datetime.fromisoformat(m2['start']),True)
    x=json.loads(f['C3431'])
    h=x['h5py']
    log('IDENTITY raw fields',x['reported'],h['directory'],h['tags'],'build',h['build'],'release',x['release'],'loaded',x['loaded'],'authorization',x['authorization'])
    log('COUNTS declared',len(h['declared']),'extension declarations only',sum(n.endswith('.so') for n in h['declared']),'not actual deployment or load evidence')
    log('RECORD history in receiver 115-117',h['record_sha256'])
    log('COVERAGE from retained output',sorted(Counter((s.split()[0],s.split()[1].split('.')[0]) for s in f['C4849'].decode().splitlines() if s.startswith(('POS ','NEG '))).items()))
    put(Z/'echo_r2'/'accept_id7_r2.txt',f['C4849'])
    for n,t in enumerate(f['C4811'].decode().splitlines(),1):
        if 'def ' in t or 'source' in t or 'authorization' in t:log('CONTACT',n,t)
    log('SUMMARY windows from own mandate lines. Report of authenticated software declarations, no new measurement.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
