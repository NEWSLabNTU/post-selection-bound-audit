"""Build only the S6 desktop adaptation; never execute a candidate or SSH."""
from pathlib import Path
import difflib,json
R=Path(__file__).resolve().parent
T5=R.parents[2]
E=T5/'cl286_noise_controls_execution'
src=(E/'c827_go/p14_small_native_cl562.py').read_text(encoding='utf-8')
s=src
s=s.replace('C=Path(__file__).resolve().parent;B=C.parent',"C=Path(__file__).resolve().parent;B=Path(r'D:\\Codex\\2026-10-23\\task-5\\cl286_noise_controls_execution')\nfrom f4_guard import install\ninstall()")
s=s.replace("payload=C/'p14_small_payload_cl562'","payload=C/'payload'")
s=s.replace("plan['cases']==['F1']", "plan['cases']==['F4a','F4b','F4c','F4d','F4e','F4old','F4main']")
s=s.replace("payload/'production_config.json'","payload/'RESOURCE_CONFIG.json'")
s=s.replace("small_fixture_during_cl308_authorized","synthetic_f4_authorized")
s=s.replace('154cc95c81ebc16f02d82a08b8594efc0328783ef794f50ff1e75a6768b1715c','a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111')
s=s.replace("    assert a['lock_holder_sha256']==sha(C/'p14_lock_small_cl562.py')\n",'')
s=s.replace("    formal=Path(plan['formal_log']);log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()\n    with log.open('xb') as f:f.write(formal.read_bytes())", "    log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';log.parent.mkdir()\n    with log.open('xb') as f:f.write((C/'SYNTHETIC_BASELINE.md').read_bytes())")
start=s.index("    info=load(root/'PREPARED.json');formal=")
end=s.index('    calls=[];',start)
s=s[:start]+"    info=load(root/'PREPARED.json');log=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'\n    from cl822_scope import install_scope\n    install_scope(rec);sys.path.insert(0,str(code));import cl286_controller as CT\n"+s[end:]
s=s.replace('    withholding=True\n','')
s=s.replace("        if withholding:value['receipts']=[r for r in value['receipts'] if r['receipt']['role']=='A1']\n",'')
s=s.replace("        result=ack(value,*args,**kwargs)","        save(rec/('ack_%04d.before.json'%len(snapshots)),dict(at=time.time(),snapshot=value,log_sha256=sha(log)))\n        result=ack(value,*args,**kwargs)\n        save(rec/('ack_%04d.after.json'%len(snapshots)),dict(at=time.time(),log_sha256=sha(log),last_number=CT.last_number(log.read_bytes())))")
s=s.replace("dict(formal_sha256=before,script_sha256=sha(__file__))","dict(synthetic_baseline_sha256=sha(log),script_sha256=sha(__file__))")
start=s.index('        from verify_f3 import witness,finish')
end=s.index('    except BaseException',start)
s=s[:start]+"        from f4_check import exercise\n        save(rec/'checker_identities.json',{n:sha(C/n) for n in ('f4_check.py','f4_predicates.py')})\n        exercise(sys.modules[__name__],CT,args,root,rec,log,initial_number,plan,approval_path,info)\n"+s[end:]
s=s.replace('formal_sha256=sha(formal)','synthetic_log_sha256=sha(log)')
start=s.index('\ndef check_failed_case(')
end=s.index('\ndef main():',start)
s=s[:start]+s[end:]
start=s.index('\ndef main():')
s=s[:start]+'''
def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);p.add_argument('--case',required=True,choices=('F4a','F4b','F4c','F4d','F4e','F4old'));args=p.parse_args()
    case_main(args.case,args.approval)
if __name__=='__main__':main()
'''
(R/'native_driver.py').write_text(s,encoding='utf-8')
(R/'NATIVE_DRIVER.diff').write_text(''.join(difflib.unified_diff(src.splitlines(True),s.splitlines(True),fromfile='c827_go/p14_small_native_cl562.py',tofile='s6_f4_01/native_driver.py')),encoding='utf-8')
guard='''"""Block all operational journal reads before imports, hashing or driver actions."""
from pathlib import Path
import os,sys
T5=Path(r'D:\\Codex\\2026-10-23\\task-5')
BLOCKS=[os.path.normcase(str((T5/p).resolve())) for p in ('cl149_seed2_usability_gate','cl846s_cl286_rev11_release_judgement','cl851s_cl286_fable_rev12_judgement')]
def install():
    def hook(event,args):
        if event!='open' or not args or not isinstance(args[0],(str,bytes)):return
        p=os.path.normcase(str(Path(os.fsdecode(args[0])).resolve()))
        if any(p==r or p.startswith(r+os.sep) for r in BLOCKS):raise PermissionError('CL849 S6 protected path blocked before open')
        if p.endswith(('.h5','.hdf5')):raise PermissionError('CL849 S6 HDF5 open blocked')
    sys.addaudithook(hook)
'''
(R/'f4_guard.py').write_text(guard,encoding='utf-8')
(R/'cl822_scope.py').write_bytes((E/'c827_go/cl822_scope.py').read_bytes())
(R/'SYNTHETIC_BASELINE.md').write_text('# Synthetic-only access journal\n\n1. S6 synthetic baseline; no data access.\n2. S6 fixture preparation; no labels.\n\n## Pending synthetic receipts\n\n## Notes\n',encoding='utf-8')
print(json.dumps({'built':['native_driver.py','f4_guard.py','cl822_scope.py','SYNTHETIC_BASELINE.md','NATIVE_DRIVER.diff'],'remote_actions':0}))
