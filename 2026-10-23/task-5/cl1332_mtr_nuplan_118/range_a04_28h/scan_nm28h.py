"""V4 local scan. This thread only, from its 28H assignment to this call."""
from pathlib import Path
import hashlib, json, mmap, re, sys
W=Path(__file__).resolve().parent
S=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
marker=b'DISPATCH_RANGE_AND_SOURCES_28H'
docs={
 "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md": "前提 §0 派发与适用范围",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt": "前提 §0 派发与适用范围",
 "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_resume_28h.json": "前提 §0 派发与适用范围",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_A04_COUNTS_AND_VIEWS_28E.md": "前提 §0、§1 接点",
 "cl_mainline_coord_resume_20261226/takeover/RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md": "前提 §0、§1 接点",
 "cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md": "前提 §0、§1 接点",
 "cl1329_keyan11/range_a04_28d/HANDOFF_A04_28D.md": "前提 §0、§1 接点",
 "cl1329_keyan11/range_a04_28d_distance/HANDOFF_A04_DISTANCE_28D_01.md": "前提 §0、§1 接点",
 "cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md": "前提 §0、§1 接点",
 "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 §0 派发与适用范围",
 "cl1332_mtr_nuplan_118/range_a04_28d/CLAIMS_HANDOFF_NM_A04_28D.txt": "前提 §0、§1 接点",
 "cl1329_keyan11/range_a04_28d/CLAIMS_HANDOFF_A04_28D.txt": "前提 §0 派发与适用范围",
 "cl1329_keyan11/range_a04_28d_distance/CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt": "前提 §0 派发与适用范围",
 "cl1329_keyan11/range_a04_28e/CLAIMS_HANDOFF_COUNTS_28E.txt": "前提 §0 派发与适用范围",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt": "前提 §0 派发与适用范围",
 "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt": "前提 §0 派发与适用范围",
 "cl1332_mtr_nuplan_118/range_a04_28h/step0_nm28h.py": "工具 §0 本机签收",
 "cl1332_mtr_nuplan_118/range_a04_28h/records/step0_nm28h.txt": "前提 §0 派发与适用范围",
 "cl1329_keyan11/range_a04_28d_distance/history_d1.py": "前提 §0、§1 接点",
 "cl1329_keyan11/range_a04_28d_distance/summary_d1.py": "背景 §1 下游接口只读",
 "cl1329_keyan11/range_a04_28e/counts_e.py": "背景 §1 下游接口只读",
 "cl1332_mtr_nuplan_118/range_a04_28h/nm28h.py": "前提 §0、§1 接点",
 "cl1332_mtr_nuplan_118/range_a04_28h/cases_nm28h.py": "前提 §2 手例、预期和验收",
 "cl1332_mtr_nuplan_118/range_a04_28h/verify_nm28h.py": "前提 §2 手例、预期和验收",
 "cl1332_mtr_nuplan_118/range_a04_28h/run_nm28h.py": "前提 §2 手例、预期和验收",
 "cl1332_mtr_nuplan_118/range_a04_28h/PLAN_NM_A04_28H.md": "前提 §2 手例、预期和验收",
 "cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_PLAN_NM_A04_28H.txt": "前提 §2 手例、预期和验收",
 "cl1332_mtr_nuplan_118/range_a04_28h/records/accept_nm28h.txt": "前提 §2 原输出",
 "C:/Users/12254/.codex/skills/research-core/SKILL.md": "工具 第07版及文证门",
 "C:/Users/12254/.codex/skills/research-analysis/SKILL.md": "工具 第07版及文证门",
 "cl635_skills_release_active/ENVIRONMENT.md": "工具 第07版及文证门",
 "cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 第07版及文证门",
 "cl958_reviewer_tools_v6/r3/review_rules.py": "工具 第07版及文证门",
 "cl958_reviewer_tools_v6/r3/gate_all.py": "工具 第07版及文证门"
}
rx=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(d):return hashlib.sha256(d).hexdigest()
def sig(s):return sha(s.encode())
with (W/'records/scan_nm28h.txt').open('x',encoding='utf-8') as f:
    def say(*x):print(*x,file=f,flush=True)
    def pin():
        seen=sha(Path(__file__).read_bytes())
        say('script observed',seen,'expected',sys.argv[1])
        if seen!=sys.argv[1]:raise SystemExit('scanner changed')
    pin()
    say('Active session only. SHA of each tool input, source byte offset, command-pattern hits. No old task or separate thread parsed.')
    calls=hits=0
    dispatch_calls={}
    with S.open('rb') as src,mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ) as m:
        i=m.find(marker)
        say('28H marker',i,'snapshot bytes',len(m))
        if i>=0:
            m.seek(m.rfind(b'\n',0,i)+1)
            while m.tell()<len(m):
                at=m.tell()
                raw=m.readline()
                if not raw.endswith(b'\n') or b'response_item' not in raw[:200]:continue
                a=json.loads(raw)
                u=a.get('payload',{})
                typ=u.get('type','')
                key=u.get('call_id','')
                if typ in ('function_call','custom_tool_call'):
                    text=str(u.get('input',u.get('arguments','')))
                    names=[Path(p).name for p in docs if p in text or Path(p).name in text]
                    flags=[v.group().strip() for v in rx.finditer(text)]
                    calls+=1
                    hits+=len(flags)
                    dispatch_calls[key]=at
                    say('tool',at,a.get('timestamp'),u.get('name'),sig(text),'flags',flags,'mentions',','.join(names))
                elif typ in ('function_call_output','custom_tool_call_output') and key in dispatch_calls:
                    reply=str(u.get('output',''))
                    if '28H NM fictional routing only, complete.' in reply:
                        for val in re.findall(r'"exit_code"\s*:\s*(-?\d+)',reply):
                            say('acceptance return from tool',dispatch_calls[key],'observed',val,'expected 0')
                    if '24bd5f3713e6078d242af94c99c7f2565aa24cd1e62a4ce760a01478a609399d' in reply and 'SUMMARY bound=' in reply:
                        say('plan fill receipt from tool',dispatch_calls[key])
    say('Tool calls observed',calls,'lexical tokens',hits,'expect no destructive or remote action. Search literals in this scanner are not commands.')
    say('Manual path resolution from the same calls, including JS state helpers, fixed input declarations and generated artifacts:')
    for p,k in docs.items():say(k,p)
    say('Invocation §0 python -IB -X utf8 cl1332_mtr_nuplan_118/range_a04_28h/step0_nm28h.py fb65800804659e94265737ebddaf47fdb5b0934a7f4d5632e8097d08e6970997')
    say('Invocation §2 python -IB -X utf8 cl1332_mtr_nuplan_118/range_a04_28h/run_nm28h.py 4408d52911745aec2e2912893a8c817ff59e45e14e44c213d3a11e426d1e5e3a 24bd5f3713e6078d242af94c99c7f2565aa24cd1e62a4ce760a01478a609399d e91fc9154116a59622b32036d5bd4c1e3279702490bd147dcb553299b638c06d')
    say('Tooling: local folder and records creation, input pins, active-session marker; this scanner and its output, handoff and receipt added at end.')
    say('No server action or missing fixture input. Uncovered: library internals, dynamic resolution, content after snapshot. No noise branch record accessed.')
    pin()
print('Calls',calls,'tokens',hits)
