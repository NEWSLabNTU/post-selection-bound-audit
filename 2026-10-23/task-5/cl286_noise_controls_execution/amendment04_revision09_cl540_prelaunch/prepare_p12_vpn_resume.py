"""User authorizes continuing after VPN reset; retain five complete cases.

Original process probe found no matching original SSH-stdin process. Only the
incomplete sixth case is rerun from its start (no resumable hash checkpoint),
then the originally scheduled P9 checks. No completed case is repeated. All
comparison expressions, thresholds and source bindings remain byte-identical.
"""
from pathlib import Path
import difflib,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[json.loads(l) for l in (R/'p12_p9_r1_query.stdout.txt').read_text().splitlines() if l.startswith('{')]
completed=[r for r in rows if r.get('kind')=='P12_result'];keys={(r['seed'],r['amplitude_index']) for r in completed}
expected={(s,a) for s in ('20261006','20261007','20261008') for a in (0,1)};remaining=expected-keys
assert len(completed)==len(keys)==5 and all(r['passed'] for r in completed) and remaining=={('20261008',1)}
probe=json.loads((R/'vpn_resume_probe.stdout.txt').read_bytes());assert probe['matching_processes']==[]
old=C/'p12_p9_r1_remote_query.py';text=old.read_text(encoding='utf-8')
anchor='        for ai in (0,1):\n'
assert text.count(anchor)==1
replacement=anchor+"            if (seed,ai) != ('20261008',1):continue  # five completed cases adopted from retained raw evidence\n"
new=text.replace(anchor,replacement);query=C/'p12_p9_vpn_resume_query.py'
with query.open('x',encoding='utf-8',newline='\n') as f:f.write(new)
runner=(C/'run_p12_p9_r1_query.py').read_text(encoding='utf-8').replace('p12_p9_r1','p12_p9_vpn_resume').replace('p12_p9_vpn_resume_remote_query.py','p12_p9_vpn_resume_query.py')
with (C/'run_p12_p9_vpn_resume.py').open('x',encoding='utf-8',newline='\n') as f:f.write(runner)
with (R/'p12_vpn_resume.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(text.splitlines(True),new.splitlines(True),fromfile=old.name,tofile=query.name)))
with (R/'P12_VPN_RESUME_PLAN.json').open('x',encoding='utf-8') as f:json.dump(dict(authority='User: 不要停止，刚才是vpn重连了',reason=__doc__,adopted_completed_cases=completed,remaining_cases=sorted(remaining),original_raw_sha256=sha(R/'p12_p9_r1_query.stdout.txt'),process_probe_sha256=sha(R/'vpn_resume_probe.stdout.txt'),old_query_sha256=sha(old),new_query_sha256=sha(query),comparison_change='none; only skip already completed seed/amplitude cases',old_stop_record_retained=True),f,ensure_ascii=False,indent=2)
print(json.dumps(dict(adopted_cases=5,new_query_cases=1,then_P9_comparisons=12,query_sha256=sha(query))))
