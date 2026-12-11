# -*- coding: utf-8 -*-
from pathlib import Path
import json,hashlib,re,os,subprocess,sys
O=Path(__file__).resolve().parent;T=O.parents[1];R=O/'p6_original_runlog'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:f.write(v if isinstance(v,str) else json.dumps(v,indent=2))
b=(R/'original_run.log').read_bytes();lines=b.splitlines(keepends=True);events=[];off=0;denials=[]
for i,line in enumerate(lines,1):
 text=line.decode('utf-8','replace')
 if any(x in text for x in ['P14_DENIED','HDF5 forbidden','HDF5/H5Truth','real HDF5 or formal journal forbidden']):denials.append(dict(line=i,offset=off,operation='guard denial candidate',target_class='HDF5/formal journal',disposition='requires semantic interpretation'))
 if 'AcknowledgementTimeout:' in text or 'P14_CAPACITY' in text or '[wrap_cl168] rc=' in text:events.append(dict(line=i,offset=off,kind='ack_timeout' if 'AcknowledgementTimeout:' in text else 'capacity' if 'P14_CAPACITY' in text else 'cross_return'))
 off+=len(line)
obs=load(O/'OBSERVATIONS.json');timeline=load(O/'TIMELINE.json');guard=load(O/'records/p6_audit/guard_table.json');code=load(O/'records/p6_audit/code_locations.json')
first=obs['first'];final=obs['final'];generations=[]
for v in [first,final]:
 generations.append(dict(run_id=v['run_id'],generation=v['launch']['generation'],pid=v['launch'].get('pid'),started=v['launch'].get('started'),terminal=v.get('terminal'),roles=[x['receipt']['role'] for x in v['receipts']],entry=v['launch'].get('command')))
save('records/assessment.json',dict(bytes=len(b),lines=len(lines),sha256=sha(R/'original_run.log'),guard_denial_candidates=denials,events=events,generations=generations,scope='entire retrieved original byte stream; no extra remote call',proposed_P6='UNKNOWN',limitations=['log lines have no per-process PID/generation/timestamp for complete attribution','stable transfer does not prove no prior truncation/rotation','static guard installation evidence is retained; log lacks positive per-child installation/exit coverage markers']))
counts=dict(denials=len(denials),capacity=sum(x['kind']=='capacity' for x in events),ack_timeout=sum(x['kind']=='ack_timeout' for x in events),cross_returns=sum(x['kind']=='cross_return' for x in events))
source=load(R/'records/source_identity.json');wr=load(R/'records/wrapper_record.json');timeout=[e for e in events if e['kind']=='ack_timeout']
body=f'''# CL286 original N run log: P6 retrieval addendum
Tier 1 - Incomplete attribution could overstate rehearsal coverage; retain the raw evidence and unresolved scope.
Action: none

## Disposition
Proposed P6 verdict: UNKNOWN. The original log was retrieved successfully, closing the missing-file transfer gap. It does not close all generation/process attribution and historical completeness premises. This is neither a demonstrated prohibited access nor approval for formal truth access. P1-P5 and the separate historical tool-audit coverage are unchanged. [C01][C02][C03]

## Step zero and transfer
The dispatched draft and adjacent receipt matched; all five referenced digests matched. A check plan, request digest, wrapper identity and invocation were recorded before the single foreground transfer. The logged request ran nvidia-smi first, then read exactly one regular file with no directory discovery or remote writes. No retry or alternate file was used. [C04][C05][C06]

The source is the original cases/N/truth_run_01/run.log. Its fully resolved path was unchanged, lstat and open-fd identity agreed, and dev/inode/mode/size/mtime/ctime stayed stable across the read. Decoded length equalled source size and the local SHA equalled source SHA. The payload was saved as original_run.log, separate from metadata; console truncation is not payload truncation. [C01][C07][C08]

Raw bytes: {len(b)}; lines: {len(lines)}. Source observation time: {source['observed_at']}. Wrapper record: `{wr['path']}`; wrapper SSH rc: {wr['meta']['rc']}. Source digest and exact identity fields are in records/source_identity.json; raw-file digest is bound below. [C01][C07][C09]

## Generation coverage
| Segment | Existing identity and chronology | Log mapping | Remaining coverage limit |
|---|---|---|---|
| Generation 1 | PID {generations[0]['pid']}; start {generations[0]['started']}; terminal {generations[0]['terminal'].get('status')} | C1 acknowledgement traceback at line {timeout[0]['line'] if timeout else 'UNKNOWN'}, byte offset {timeout[0]['offset'] if timeout else 'UNKNOWN'} | Earlier capacity/scoring output has no complete per-PID timestamped boundary; no precise time can be assigned to every byte |
| Interruption/resumption | Same run id; planned C1 timeout followed by continue_intent in saved timeline | Capacity and scoring output continues after the traceback | This ordering is consistent with the saved continuation; does not independently label every child or prove no prior truncation |
| Generation 2 | PID {generations[1]['pid']}; start {generations[1]['started']}; terminal {generations[1]['terminal'].get('status')} | Later cross-scorer return markers and scoring progress; all saved receipts completed | Parent/role attribution derives from saved launch and receipt evidence, not PID tags in this log |

The generation rows are bound to records/assessment.json and the prior OBSERVATIONS/TIMELINE records. The traceback text says “24-hour acknowledgement deadline expired”; the installed N runtime deliberately changes the first-generation C1 deadline to two seconds and restores it afterward. Thus this is the planned acknowledgement failure, not a HDF5 guard denial. [C02][C03][C10][C11]

## Guard events and installation
Across the complete retrieved stream: {counts['denials']} denial candidates, {counts['capacity']} capacity markers, {counts['ack_timeout']} acknowledgement-timeout markers and {counts['cross_returns']} cross-return markers. Event offsets are retained in assessment.json. There is no guard event for which a prohibited operation/target/time or blocked disposition can be reported. Absence of such markers does not independently count successful opens. [C02]

Existing installation evidence places the audit hook and HDF5/H5Truth sentinels in p14_runtime.install before T.main, and the detached entry is replaced with p14_entry. Preparation baseline children install their hook at function entry; preparation and comparison stderr cover their own subprocesses. Those previously accepted logs were not retrieved again. The original P6 is assessed within this registered guard scope, without requiring a new system tracer. [C10][C11][C12]

Remaining uncertainty is precise: this log does not positively identify every guarded child's coverage interval, and present stable identity/size does not establish whether earlier bytes were ever truncated or rotated. The saved static redirection uses append for both generations, but no new rotation listing or extra remote evidence was requested. The self-reported zero in the comparison output remains a result field, not an independent open counter. No direct contradictory access evidence was found in the retrieved log. Therefore UNKNOWN is retained rather than PASS or FAIL. [C01][C02][C10][C11][C12]

## Premises, audit and limits
Premises: source identity/validation/raw bytes support the transfer conclusion; saved generations/timeline support chronology; guard/code tables support installation scope. Tools: retrieve_original_runlog.py and assess_original_runlog.py, plus the dispatch-bound ssh_log.py. Background: the prior conditional gate and P6 addendum. New files and their digests are in SHA256SUMS.txt. [C04][C06][C10][C11][C13][C14]

The request and invocation are the exact audit record for this transfer: one wrapper call, one regular-file open, no remote file creation, no process signal, no N launch/resume, and no formal protected-input read. Historical tool audit is not promoted by this transfer. Unread scope: rotation files, other remote files, protected inputs and other session fragments. No Wayformer action. Submission closes this retrieval on the available evidence and awaits coordinator review. [C05][C06][C09][C12]
'''
files=[R/'original_run.log',R/'records/assessment.json',O/'OBSERVATIONS.json',R/'records/step0.json',R/'request.sh',R/'records/invocation.json',R/'records/source_identity.json',R/'records/validation.json',R/'records/wrapper_record.json',O/'records/p6_audit/code_locations.json',O/'TIMELINE.json',O/'ADDENDUM_P6_TOOL_AUDIT_r1.md',O/'retrieve_original_runlog.py',Path(__file__)]
body+='\n```claims\n'+'\n'.join(f'C{i:02} | sha | {p.relative_to(T).as_posix()} | {sha(p)}' for i,p in enumerate(files,1))+'\n```\n'
save('ADDENDUM_P6_ORIGINAL_RUNLOG.md',body);doc=R/'ADDENDUM_P6_ORIGINAL_RUNLOG.md'
env=os.environ.copy();env['T5_ROOT']=str(T)
q=subprocess.run([sys.executable,str(T/'cl637_reviewer_tools_v4/commit_gate.py'),str(doc),'--expect-sha',sha(doc)],capture_output=True,env=env)
save('records/gate.stdout.txt',q.stdout.decode('utf-8','replace'));save('records/gate.stderr.txt',q.stderr.decode('utf-8','replace'))
files=[p for p in R.iterdir() if p.is_file()]+[p for p in (R/'records').iterdir() if p.is_file()]+[O/'retrieve_original_runlog.py',Path(__file__)]
save('SHA256SUMS.txt','\n'.join(f'{sha(p)}  {os.path.relpath(p,R)}' for p in files)+'\n')
print(json.dumps(dict(doc=str(doc),sha256=sha(doc),manifest_sha256=sha(R/'SHA256SUMS.txt'),gate_rc=q.returncode,counts=counts)))
if q.returncode:print(q.stdout.decode('utf-8','backslashreplace').encode('ascii','backslashreplace').decode())
