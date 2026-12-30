"""28I direct ordinary administrative title candidates only, no recursion or file contents."""
from pathlib import Path
import hashlib,re,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
M='cl1332_mtr_nuplan_118'
E='cl829_mtr_formal_training_entry/exec'
bases=[M,M+'/exec',E,E+'/mtr_dev_input_20261212',E+'/mtr_policy31_20261212',
       E+'/eval_4090_118_20261212',E+'/eval_4090_production_20261212',M+'/run_dev08_118_pc01']
deny=re.compile(r'(?i)(?:womd|waymo|private|truth|holdout|heldout|_ho\d|seal|reject|refus|failed|stop|denied|error|raw_|protect|unsafe|secret|result_|log_|_log\.|label_read|archive|cl1330_mt|aux_dev_pc28)')
positive=re.compile(r'(?i)noise|perturb|jitter|_n1b?_|_n2_|zero_amp|noised|noisy|_n0[89]_|n10_|_dev_input|_input_dev|_history|_coverage|_roster|_cache|_pool|_all_input|_projection|_full_order|_membership|_candidat|_window|_a04|_policy31|nuplan_dev|dev0[78]|nuplan0[78]|cl1017')
start=re.compile(r'(?i)^(?:CLAIMS_|ACCEPT|RECEI|AUTH|ISSUE|ORDER|DISPATCH|RELEASE|HANDOFF|HANDOVER|REPORT|INDEX|SIGN|CLOSE|EVIDENCE|DEPLOY|PROOF|APPLY|VERIFY|DELIVER)')
def sha():return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
with (W/'records/title_i.txt').open('x',encoding='utf-8') as f:
    def log(*args):print(*args, file=f,flush=True)
    def pin():
        actual=sha()
        log('script observed',actual,'expected',sys.argv[1])
        if actual!=sys.argv[1]:raise SystemExit('changed')
    pin()
    log('New scope: immediate ordinary authority and acceptance names. No contents. No count expectation. Existence of a name is not proof of acceptance.')
    for d in bases:
        p=T/d
        log('scope',d)
        if not p.is_dir() or p.is_symlink():
            log('no eligible scope');continue
        for item in sorted(p.iterdir(),key=lambda q:q.name):
            n=item.name
            if deny.search(n):continue
            hit=positive.search(n)
            if not hit and d not in (bases[3],bases[4]):continue
            if n.endswith(('.txt','.md')) and start.match(n):
                log('administrative-name',n)
            elif hit and '.' not in n and re.search('(?i)noise|perturb|_n1b?_|_n2_|noised|noisy|_n0[89]_|n10_|_coverage|_full_order|_membership|_history|_roster|delivery|handover|signoff',n):
                log('directory-name-only',n)
    pin()
print('Administrative names only')
