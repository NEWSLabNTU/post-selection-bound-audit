"""28J. Trace explicit signed program references, not stored data, logs or older refusals."""
from pathlib import Path
import hashlib,sys,re
W=Path(__file__).resolve().parent
T=W.parents[1]
P={
 "07": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt",
  "538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7"
 ],
 "08": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt",
  "b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"
 ],
 "build": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md",
  "cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab"
 ],
 "noise": [
  "cl829_mtr_formal_training_entry/exec/mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md",
  "103e8fe8dc8fd0620f4786f42d0b1388071e790a05157d183ed9c24c6c590498"
 ],
 "previous": [
  "cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md",
  "737affec66fe6162ca03c54a1191872e478c7850b4b5868bd01a069a773b34f9"
 ]
}
E='cl829_mtr_formal_training_entry/exec'
M='cl1332_mtr_nuplan_118'
forbidden=re.compile(r'(?i)(?:womd|waymo|private|protect|trial_fail|reject|denied|holdout|heldout|seal|truth|_ho\d|keytable|cl1330_mt|identity_table|_log[/\\]|ssh_log|\.lock|archive|aux_dev_pc28)')
def h(b):return hashlib.sha256(b).hexdigest()
with (W/'records/edges_j.txt').open('x',encoding='utf-8') as f:
    def log(*a):print(*a,file=f,flush=True)
    def same(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def pin():same('self',h(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    for key,(rel,d) in P.items():
        b=(T/rel).read_bytes()
        same(key,h(b),d)
        lines=b.decode('utf-8-sig').splitlines()
        if key in ('07','08'):
            same(key+' document receipt',lines[-1],'RESULT: PASS')
        for j,line in enumerate(lines,1):
            s=line.replace(chr(92),'/')
            if forbidden.search(s):continue
            m=re.match(r'^(C\d+)\s+(sha|line|exec)\s+(.+?)\s+expected\s+([a-f0-9]{64})',s)
            if not m:continue
            tag,mode,path,sha=m.groups()
            if path.lower().startswith(T.as_posix().lower()+'/'):
                path=path[len(T.as_posix())+1:]
            if path.startswith((E+'/',M+'/')) and path.endswith(('.py','.sh')):
                log('reference',key,j,tag,path,sha)
            if (key,tag) in (('07','C02'),('08','C01')) and path.endswith('.md'):
                log('parent',key,j,tag,path,sha)
    # Adjacent local source namespaces of the original production ledger and noise plan.
    for directory in (E+'/mtr_noise_20261212',E+'/mtr_noise_20261212/tools',
                      E+'/eval_4090_production_20261212/tools',E+'/eval_4090_118_20261212'):
        p=T/directory
        log('program boundary',directory)
        if not p.is_dir() or p.is_symlink(): continue
        for item in sorted(p.iterdir(),key=lambda q:q.name):
            if forbidden.search(item.name):continue
            if item.suffix in ('.py','.sh') and not item.is_symlink():
                log('source name only',item.name)
            elif directory.endswith('mtr_noise_20261212') and re.fullmatch('(?:[a-z0-9_]*[a-z_])?(?:tools|pack|package|src|code|scripts|implementation|runtime|bundle|payload|r[0-9]+)(?:_[a-z0-9]+)*',item.name):
                log('program directory name only',item.name)
    log('No reference targets opened. No evidence of execution implied by a program title.')
    pin()
print('Scoped program edges only')
