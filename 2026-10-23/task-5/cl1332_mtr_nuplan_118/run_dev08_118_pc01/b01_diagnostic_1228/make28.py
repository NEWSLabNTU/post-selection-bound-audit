"""Build review-only shells from pinned local source. Nothing here submits or imports a model."""
from pathlib import Path
import hashlib,ast,json,re,sys,traceback,contextlib,difflib
W=Path(__file__).resolve().parent
FILES={
 "C2620": [
  "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
  "61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4"
 ],
 "C2457": [
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
  "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
 ],
 "C2920": [
  "cl1332_mtr_nuplan_118/exec/score_gates/b10_float64.py",
  "c32d74dd9bb8e8345aa6e72924cf57e20fc538abe17a56cba67d343a4df410f7"
 ],
 "C2922": [
  "cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py",
  "da9295aa6adfae1676617d8155f4729b77f392a1c32783240d7dd092d4ebd1a4"
 ],
 "C2923": [
  "cl1332_mtr_nuplan_118/exec/supp01/tools/diag_full_s06.py",
  "d7c1c320317c8ae6bad11ef9610758fc715e31ca844041e265397c57ae73ba82"
 ],
 "C2924": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/diag_map_selection_r2.py",
  "d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537"
 ],
 "C2801": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt",
  "10a6d1fa8c938fd14c5c3a8bb153c3009bbb0599992a9d6552267b134c0ea91c"
 ],
 "C2042": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
  "93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"
 ],
 "C2043": [
  "cl820_labdrive_loader/exec/transport.py",
  "4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"
 ],
 "C2463": [
  "cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py",
  "468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262"
 ],
 "C3300": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/checks28.py",
  "3bd7e30b206a57a7f35198637b7d5947f3cf508e0cce59b7c2174b0d610c006d"
 ],
 "C3301": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/resources_08.py",
  "522e20c89ce629edfbe6297a9a87dd1a3ae6617022c631cc893cea0a57ebc34b"
 ],
 "C3302": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/stage28.py",
  "30ae0740d521ae09c620deb3425234aab59eb94b854010453967ed95e2b38442"
 ],
 "C3303": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/ENV_118_08.sh",
  "2b8a2cb23404d790854f6ff97db11a4a2627758dfd3db36438c730d6238fd827"
 ]
}
STAGES={'D01':(3,10752,48),'G01':(4,4608,12),'F01':(3,10752,20),'J01':(0,0,2)}
PREFIX="nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?\nset -eu\numask 077\nexec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - "
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def put(n,t):
    b=t.encode()
    with (W/n).open('xb') as f:f.write(b)
    eq(n,sha((W/n).read_bytes()),sha(b))
def rng(s,a,b):return '\n'.join(s.splitlines()[a-1:b])+'\n'
def sources():
    data={}
    for k,(p,d) in FILES.items():
        b=Path(p).read_bytes()
        eq(k,sha(b),d)
        data[k]=b.decode('utf-8-sig').replace('\r\n','\n')
    return data
def derive(d):
    old=d['C2620']
    # Same job, original model, interpreter, effective GPU and thread environment.
    control=rng(old,9,10)+rng(old,14,21)+rng(old,23,23)+rng(old,58,58)+rng(old,62,69)+rng(old,72,73)+rng(old,95,99)
    control+='def environment(gpu):\n'+rng(old,191,195)+'    return env\n'
    def first(n):return re.findall('[a-f0-9]{64}',rng(old,n,n))[0]
    control+="HEADER=%r\nEVAL=%r\nWEIGHTS=%r\nA1=%r\nBUILDER=%r\nGATE=%r\nORDERS=%r\n"%(
        first(25),first(150),first(151),re.findall('[a-f0-9]{64}',rng(old,151,151))[1],first(152),FILES['C2457'][1],first(31))
    b=json.loads(d['C2801'].splitlines()[11].split(' ',1)[1])
    eq('B01 disposition',b['status'],'over_line')
    control+='SUMMARY=%r\nDETAIL=%r\n'%(b['sha'],b['detail'])
    eq('bound orders',first(31),'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6')
    eq('program',first(17),FILES['C2463'][1])
    d64='import sys\n'+rng(d['C2923'],20,65)
    sel=rng(d['C2924'],27,61)
    # Add observations and an identity check, retaining every original line.
    guard="            need(spec['orders']['%s:%d' % (wid, q)] == G.orders_for(k), 'bound permutations')\n"
    axis="""    decoder = adapter.model.motion_decoder
    declared = getattr(decoder, 'num_decoder_layers', None)
    if declared is None:
        declared = len(decoder.map_decoder_layers)
    signature, observations = None, 0
"""
    observe="""                signature = layer_signature(declared, tuple(tuple(v.shape) for v in sel.layers), int(o['traj'].shape[1]), signature)
                observations += 1
"""
    capture="""    G.new_json(Path(a.out) / ('axis_%02d.json' % a.index), dict(dimensions=signature, layers=declared, observations=observations))
"""
    ck=d['C3300']
    audit=ck[ck.index('def layer_signature'):ck.index('def outcome')]
    def insert(s,after):
        return ''.join(l+after.get(i,'') for i,l in enumerate(s.splitlines(True),1))
    dic={'precision28.py':insert(d['C2920'],{20:audit,39:axis,48:guard,65:observe,78:capture}),
         'neighbours28.py':insert(d['C2922'],{137:guard}),
         'diag_full_s06.py':d64,'diag_map_selection_r2.py':sel}
    return control,dic
def render(stage,control,dic,d):
    parents={'D01':{},'G01':{},'F01':{'G01':'@G01_PROOF@'},
             'J01':{s:'@'+s+'_PROOF@' for s in ('D01','G01','F01')}}[stage]
    n,g,ram=STAGES[stage]
    required=[g,ram*(1<<30),40000000000,500000000000]
    files=['precision28.py','diag_full_s06.py','diag_map_selection_r2.py'] if stage=='D01' else ['neighbours28.py']
    if stage in ('G01','F01'):files.append('diag_full_s06.py')
    bundle={k:(dic[k],sha(dic[k].encode())) for k in files}
    body='\n'.join([d['C3301'],d['C3300'],control,d['C3302'],'BUNDLE='+repr(bundle),
                     'sys.exit(main28(%r,%d,%r,[0,0,0,0],BUNDLE,%r))'%(stage,n,required,parents)])
    return PREFIX+"<<'END_ACTION_08'\n"+body+"\nEND_ACTION_08\n"
def main():
    d=sources()
    control,dic=derive(d)
    diff=[]
    for k,(name,v) in zip(['C2920','C2922','C2923','C2924'],dic.items()):
        diff.extend(difflib.unified_diff(d[k].splitlines(True),v.splitlines(True),fromfile=k,tofile=name))
    put('included.diff',''.join(diff))
    for stage in STAGES:
        text=render(stage,control,dic,d)
        put('REQ_'+stage+('.sh' if stage in ('G01','D01') else '.sh.in'),text)
if __name__=='__main__':
    with (W/'records/build28.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
