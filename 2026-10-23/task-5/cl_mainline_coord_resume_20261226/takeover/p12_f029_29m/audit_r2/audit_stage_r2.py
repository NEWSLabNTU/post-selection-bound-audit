"""Scan this run's own local commandExecution register and code. No recursion."""
from pathlib import Path
import json,re
d=Path(__file__).resolve().parent.parent
raw=(d/'records/commands_stage.jsonl').read_text(encoding='utf-8').splitlines()
print('count observed',len(raw),'expected',53,'last size observed',len(raw[-1]),'expected',0)
if len(raw)!=53 or raw[-1]!='':raise ValueError('lines')
cmds=[json.loads(l) for l in raw[:-1]]
paths=["cl_mainline_coord_resume_20261226/takeover/P12_NDP_DENSE_ADAPTERS_29M.md","cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_NDP_DENSE_ADAPTERS_29M.txt","cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/HANDOFF_NDP_P12_29M.md","cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/CLAIMS_HANDOFF_NDP_P12_29M.txt","cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py","cl1329_keyan11/primary_29a/p12_29h/intake_h.py","cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/worlds_i.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_j.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/packet_fields_j.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/ledger_fields_j.py","cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py","cl1329_keyan11/primary_29a/p12_29h/meter_h.py","cl1329_keyan11/primary_29a/p12_29h/paired_h.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/chain_i.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py","cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/training_j.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/PLAN.md","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/verify29.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/run.ps1","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/first.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/run.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/PLAN_FULL.md","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/job29.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/full29.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/run_full.ps1","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/full.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/run_full.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/diagnostic.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/diagnostic.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/REASON.md","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/diff.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/changes.diff","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/full29r2.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/run_full_r2.ps1","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/records/full.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/records/run_full.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/review.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/inputs.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/audit.py","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/commands.jsonl","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/scan.txt","cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/records/register_stage.txt"]
files=[d/Path(k).relative_to(d.relative_to(d.parents[2])) for k in paths[20:]
       if k.endswith(('.ps1','.py'))]
print('Source: current Codex turn commandExecution including argv, not stdout. File writes via editor outside commandExecution enumerated explicitly.')
print('commands',len(cmds),'files',len(files),'max length',max(len(c['command']) for c in cmds))
pat=re.compile(r'(?i)(?<![\w-])(rm|rmdir|mv|del|erase|remove-item|move-item|clear-content|set-content|out-file|copy-item|start-process|stop-process|taskkill|kill|sudo|ssh|scp|unlink|rmtree|chmod|chown|new-item|write_text|write_bytes|subprocess\.run)\b|(?:\*?>{1,2})(?![=])')
def scan(ident,body):
    for i,line in enumerate(body.splitlines(),1):
        if pat.search(line):print(ident,i,'|',line)
with (d/'records/register.txt').open('x',encoding='utf-8') as r:
    for i,cmd in enumerate(cmds,1):
        s=cmd['command']
        scan('command'+str(i),s)
        cat='背景'
        if 'run.ps1' in s or 'run_full' in s or 'diagnostic' in s or 'diff.py' in s or 'review.py' in s:cat='工具'
        if 'P12_NDP_DENSE_ADAPTERS' in s:cat='前提 0'
        print(i,cat,cmd['id'],cmd['status'],cmd.get('exitCode'),s,file=r)
    for i,path in enumerate(paths,101):
        if i<=105 or i==144:cat='前提 0'
        elif i in (110,111,112,116,117,118,119,120):cat='前提 1 2 3'
        elif i<121 or 121<=i<=126:cat='前提 1'
        elif 127<=i<=142:cat='前提 2'
        else:cat='工具'
        print('C'+str(i),cat,path,file=r)
    for p in files+[d/'audit.py',d/'review.py']:scan(p.relative_to(d),p.read_text(encoding='utf-8'))
    print('工具 本机写入经编辑器新增，列 C121–C148 及最终交接件和相邻核验、records/gate_stage.txt。原令与原件无编辑。',file=r)
    print('背景 常规源码导入、标准库及其依赖、共用入口原清单由原程序读取。误引 primary_29a/verify29.py 仅算背景，详 C131、C134。',file=r)
    print('工具 扫描后仅本目录和引证的具名程序、两文证工具、既有文证记录做摘要和回读、交接稿和相邻回执。无远程、无缺失文件断言。审计准备两脚本 audit.py、review.py 及在途调用可见 C141 C142。父命令在途，暂未入账。',file=r)

