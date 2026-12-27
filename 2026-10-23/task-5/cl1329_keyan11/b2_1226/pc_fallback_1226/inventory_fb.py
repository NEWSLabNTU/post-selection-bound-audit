from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
items=[["C29","zero_fb.py","eb40784ffc6a29818911980a943e6d73a5270bbe0f4a880eee74db93331dc455"],["C30","records/zero_fb.txt","0850740528b382a26fc21d8a7640d2d321bc1ac21e4329dbaa62c51d2bd423bf"],["C31","pins_fb.py","072de1607d1779c698ef8109c1d393437f74a5cbc155672488c07e601e6bddd6"],["C32","records/pins_fb.txt","b300941142579d2db73098760b4e3ffd89f5df4db7feb79a4fcd75d85d5d299d"],["C33","source_map.py","525e8a57b75e6fec4b8696b73c88e52f1f92eb287a9f76a13b54e8c128bb448a"],["C34","records/source_map.txt","3f1ace53a6f4108b241ff47f6be767224a3367191bacfef083290cb12cb63437"],["C35","fallback.py","f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b"],["C36","columns.py","044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c"],["C37","run_fb.py","e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579"],["C38","paper_g.py","75098c6681e20ef7ecea3a2e5461cde6ed4ac66d3f940983c7ae2036b911c8d7"],["C39","synthetic.py","55dcdad3affbae7d02cc8361f68dd16acbc0660bf781882df625454db7c6a203"],["C40","scan_fb.py","bdb586b14ec21b80b24fd6b5612fdeb8c12e59af962bdf648daa243270267a1f"],["C41","records/pre_scan.txt","2910d73cb8293c4b6c1d6328f57da191ea110230a2ce4c6f5a378a4945e506f7"],["C42","v6_fb.py","6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c"],["C45","zero_ruling_fb.py","666560fc43d84ce5edda5d673be6fc2c53276f7a90dcfcec738ae7da7c579d85"],["C46","records/zero_ruling_fb.txt","5261bfd837166cee75edfbf8139da5eaf606678da87af6f451e82236d5d69951"],["C47","header_fb.py","f20f0191869d9b25d858586df9ddd7bf3d96bdc7c780a7d942a3c4d23a22310c"],["C48","records/header_fb.txt","95edb88109bbd65b3814324733e7bade0ab809d59d5e12e4c6044e7764086d47"],["C49","PLAN_FALLBACK_PC_20261226.md","495da21123b9cc55d3c1c191f5a73aa34bdf03752d1a8fa9ca5928981ca63f77"],["C50","CLAIMS_PLAN_FALLBACK_PC_20261226.txt","1061a198438a62d68331b53efa52901f416deedb7ab5ee94d91f636de4f032e0"],["C51","records/plan_gate.txt","5a76a78bec47c10bbcc8de2ef08b89228c57ba2cfa8efc0cdea9df092ac2a365"],["C52","PLAN_FALLBACK_PC_20261226_r2.md","54c49f9eed892c6a112b18d29c9ab6849d741922ed2f69fd9a6518f8659c2481"],["C53","CLAIMS_PLAN_FALLBACK_PC_20261226_r2.txt","ce3bb7f59e55449fdd2a200128f5c96e1361cd07a2f25ae09c38f59ff0447ab2"],["C54","records/plan_gate_r2.txt","462578996e1e3a8ce89b61053a39d5d8aa54f0d48431caca7ca201a6346a45ef"],["C55","records/synthetic.txt","f81d9871856492f3b950a8cdde0208c15bbeadb5e1ee7e6ec9a1fa155386e900"],["C56","records/paper_g.txt","2c4c1d748967f8da28739ae850069dd78bc2d55431a949d421d8ae2b6e7b4386"],["C57","records/g_ref.json","7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2"]]

# Administrative handover of this task's outputs. No invocation of the candidate/checks.
for key,name,h in items:
    p=D/name
    ck(key+' '+name,hashlib.sha256(p.read_bytes()).hexdigest(),h)
    if key in ('C55','C56'):
        lines=p.read_text(encoding='utf8').splitlines()
        obs=[s.split(' observed ',1)[0] for s in lines[1:-2] if ' observed ' in s]
        print(name,'check lines excluding runner',len(obs),'of which software pre/post',sum(x.startswith('present ') or x.endswith('.py') for x in obs))
        print('observations',obs)
print('binding count',len(items))
for name in ('records/route_ok/three.json','records/route_ok/restricted/fallback.json',
             'records/route_ok/complete.json','records/route_fault/restricted/hold.json'):
    p=D/name
    ck(name+' synthetic output present',p.is_file(),True)
    print('mock',name,hashlib.sha256(p.read_bytes()).hexdigest())
print('Estimate bytes, platform-independent dense arrays only. No server queries.')
for label,n in [('M',5858*20000*8),('build',5858*20000*8*2),('one chunk',5858*500*8),('MTR draw input',5858*20000*2)]:
    print(label,n)
