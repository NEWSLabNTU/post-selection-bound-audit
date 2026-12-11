from pathlib import Path
import hashlib,importlib.util,json,sys
C=Path(__file__).resolve().parent;P=C.parent/'amendment04'
sys.path.insert(0,str(P))
import cl286_controller as ctrl
root=C.parent
stamp='20261120T181234-1795169554555555500'
tail='/connections/'+'9'*24+'_nvidia-smi/connection_failure.json'
records=[]
for name,preflight,reconnect,runid in (
    ('preflight',True,False,stamp),('truth',False,False,'truth_run_01'),
    ('preflight_attach',True,True,stamp),('preflight_continue',True,True,stamp),
    ('truth_attach',False,True,'truth_run_01'),('truth_continue',False,True,'truth_run_01'),
    ('long_external_attach',True,True,'a'*10000),('long_generated_name',True,False,'a'*10000)):
    evidence=ctrl.bounded_evidence(root,runid,stamp,preflight,reconnect)
    length=len(str(evidence))+len(tail)
    assert length<=240
    records.append(dict(mode=name,longest_path=str(evidence)+tail,characters=length))
assert ctrl.bounded_evidence(root,'truth_run_01',stamp,False,False)==root/'truth_run_01'
assert ctrl.bounded_evidence(root,'truth_run_01',stamp,False,True)==root/'truth_run_01/controller_sessions'/stamp
edge=max((ctrl.bounded_evidence(root,'a'*n,stamp,True,True) for n in range(1,301)),key=lambda p:len(str(p)))
assert len(str(edge))+len(tail)==240
records.append(dict(mode='longest_accepted_external_run_id_attach',longest_path=str(edge)+tail,characters=240))
(C/'PATH_BOUND.json').write_text(json.dumps(dict(max_characters=max(x['characters'] for x in records),records=records),indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(max_characters=max(x['characters'] for x in records),cases=len(records))))
