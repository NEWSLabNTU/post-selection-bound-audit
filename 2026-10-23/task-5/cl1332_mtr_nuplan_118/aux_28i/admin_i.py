"""28I, metadata only. Do not resolve a single embedded target."""
import hashlib, re, sys
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
E=T/'cl829_mtr_formal_training_entry/exec'
M=T/'cl1332_mtr_nuplan_118/exec'
def digest(x): return hashlib.sha256(x).hexdigest()
with (W/'records/admin_i.txt').open('x',encoding='utf-8') as out:
    def log(*x): print(*x,file=out,flush=True)
    def pin():
        got=digest(Path(__file__).read_bytes())
        log('self observed',got,'expected',sys.argv[1])
        if got!=sys.argv[1]: raise SystemExit("changed")
    pin()
    log('Title-only follow-up, nonrecursive. Authority and acceptance names, no nested objects.')
    for parent in (E/'mtr_noise_20261212',E/'mtr_scoring_20261212'):
        log('scope',parent.relative_to(T).as_posix())
        if parent.is_symlink() or not parent.is_dir():
            log('no eligible scope');continue
        for entry in sorted(parent.iterdir(),key=lambda p:p.name):
            name=entry.name
            if re.search('(?i)reject|stop|refus|seal|protect|private|held|hold|truth|womd|unsafe|fail|error|log_|result|raw_|denied',name): continue
            if re.fullmatch('(?i)(?:ACCEPT|AUTH|RECEI|ORDER|DISPATCH|RELEASE|PLAN|INDEX|HANDOFF|HANDOVER|REPORT|DELIVER|REQUEST|APPROV|ISSUE|CLAIMS_|STATUS|CLOSE|PROOF|REGISTER)[A-Za-z0-9_.-]*[.](?:md|txt|tsv)',name):
                log('admin title',name)
    log('Authority-name projections only. Ledger claims metadata are not an order or proof of production.')
    for seed in ('07','08'):
        name='CLAIMS_REPORT_MTR_NUPLAN'+seed+'_LEDGERS_118_202612'+('24' if seed=='07' else '26')+'_r2.txt'
        p=M/name
        b=p.read_bytes()
        ls=b.decode('utf-8-sig').splitlines()
        log('scope',p.relative_to(T).as_posix(),digest(b))
        # Extract claim identifiers only, never payload values, script commands, embedded paths or digests.
        tags=[]
        for j,line in enumerate(ls,1):
            c=re.match(r'^(C[0-9]+)\s+(?:sha|exec|line|json|tsv)\s+',line)
            if not c:continue
            left=line.split(' expected ',1)[0].lower()
            tag=[]
            if re.search(r'noise|perturb|noisy|jitter|zero_amp|噪声|零幅',left):tag.append('noise-word')
            if re.search(r'order|accept|receip|signoff|release|dispatch|approve|发令|签收',left):tag.append('authority-word')
            if re.search(r'dev_input|manifest|window_order|ordered_keys|history|pool|menu|slot|membership|input_id|roster',left):tag.append('input-word')
            if tag: tags.append((j,c[1],'+'.join(tag)))
        log('seed',seed,'metadata only',tags)
        log('seed',seed,'paired noise and authority word on one identifier',sum('noise-word' in t and 'authority-word' in t for _,_,t in tags),'discovery only, no absence claim')
    log('Development build handoff only. Project named methods and administrative cues by line, do not open any original receipt target.')
    p=E/'mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md'
    b=p.read_bytes()
    ls=b.decode('utf-8-sig').splitlines()
    log('scope',p.relative_to(T).as_posix(),digest(b))
    labels=['build_dev_inputs.py','check_all.py','make_package.py','A1','A3','A4','A6','A7','A8','PASS','通过','核验','接收','签收','部署','执行','实跑','产出','清单','原序','顺序','身份','成员','全量','全选','三颗','车日','锚速','主视图','掩码','完整池','可换','合法','原槽','候选','补齐','授权','拟','待','未','不含','只读','history_valid','vehicle_day','ordered','manifest','input_sha','history_sha','window_id','anchor_us','center_id','receipt','deploy','runtime']
    for j,line in enumerate(ls,1):
        if line.startswith(chr(96)*3+'claims'):break
        hits=[i for i in labels if i in line]
        if hits:log('cues',j,','.join(hits))
    log('No old refused items, outputs, raw logs or embedded references opened. No title or token implies acceptance.')
    pin()
print('ordinary metadata projection complete')
