from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parent
T5=ROOT.parents[2]
D=T5/'cl866_cl286_fable_process_consult/s12_dispatch/SUPPLEMENT_CL849_S12_LOCAL_CLOSEOUT_r2.md'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
def check(name,observed,expected):
    row=dict(name=name,expected=expected,observed=observed,match=observed==expected)
    rows.append(row);print(json.dumps(row))
    if not row['match']:raise ValueError(name)
(ROOT/'records').mkdir()
try:
    check('dispatch',sha(D),'f32e4043b7dc105eb9a3f674973927b2499d479ec18290a6537e4d80d1dce595')
    receipt=D.with_name('CLAIMS_'+D.stem+'.txt').read_text(encoding='utf8')
    check('receipt last line',receipt.strip().splitlines()[-1],'RESULT: PASS')
    check('receipt exact identity','draft sha256 after fill: '+sha(D) in receipt,True)
    pins={}
    for line in D.read_text(encoding='utf8').splitlines():
        parts=[x.strip() for x in line.split('|')]
        if len(parts)==4 and parts[1] in ('sha','exec'):
            path=T5/parts[2].replace('T5\\','').replace('\\','/')
            check(parts[0],sha(path),parts[3]);pins[str(path)]=sha(path)
    folders=[ROOT.parent/'s11_main_local_01',T5/'cl286_noise_controls_execution/amendment04_revision12_candidate',
      T5/'cl286_noise_controls_execution/c849/s7_f4_01',T5/'cl286_noise_controls_execution/c849/s8_f4_01',
      T5/'cl286_noise_controls_execution/c849/s9_ack_contract_01',T5/'cl866_cl286_fable_process_consult/s10_dispatch']
    snapshots={str(folder):{str(p.relative_to(folder)):sha(p) for p in sorted(folder.rglob('*')) if p.is_file()} for folder in folders}
    result=dict(passed=True,checks=rows,pins=pins,snapshots=snapshots)
finally:
    with (ROOT/'records/STEP0.json').open('x',encoding='utf8') as f:json.dump(locals().get('result',dict(passed=False,checks=rows)),f,indent=2)
