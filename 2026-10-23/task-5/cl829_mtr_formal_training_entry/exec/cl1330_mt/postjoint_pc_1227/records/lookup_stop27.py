from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

# Diagnosis only. Transcribe the source request and exactly its first recorded output.
# No PowerShell invocation, target read, substitution or second attempt.
session=Path.home()/'.codex/sessions/2026/12/14/rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl'
request="$ErrorActionPreference='Stop';$h='cl1347_coordinator_20261226/HANDOVER_TO_CODEX_COORDINATOR_20261226.md';$m='cl829_mtr_formal_training_entry/exec/cl1330_mt';$p=\"$m/first_read_pre06\";$s='cl_mainline_mtr_sign_20261226/SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md';$r=\"$p/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json\";$d=\"$p/DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md\";$c=\"$p/CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt\";function Show-Numbered($path,$pattern){$i=0;Get-Content -LiteralPath $path -Encoding UTF8|ForEach-Object {$i++;if($_ -match $pattern){\"$i $_\"}}};$t=\"$m/first_read_two_kept\";$b=\"$m/pc_prep_1226_b\";$z='cl_mainline_coord_resume_20261226/takeover/RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md';$cc=@{}; Get-Content -LiteralPath $z -Encoding UTF8 | ForEach-Object {if($_ -match '^(C\\d+) \\| sha \\| T5\\\\([^|]+?) \\| '){$cc[$Matches[1]]=$Matches[2]}};function Read-Paper27($key,$low=1,$high=35){$i=0; $l=Get-Content -LiteralPath $cc[$key] -Encoding utf8;foreach($v in $l){$i+=1;if($v -match '^(C|N)\\d+ \\|' -or $i -gt $high){break}; if($i -ge $low){Write-Output \"$i $v\"}}};Read-Paper27 C90 1 28;Read-Paper27 C517 1 19; Get-Content -LiteralPath \"$m/postjoint_pc_1227/records/docs27.py\" -Encoding utf8"
say('source',session)
say('V8 p27',"async (cmd,n=3000)=>await eval(load(\"pw26\"))(load('pspj')+cmd,n)")
say('V8 pw26',"async(cmd,n=3000)=>text((await tools.exec_command({cmd:load(\"dec26\")+'$t=\"$m/first_read_two_kept\";$b=\"$m/pc_prep_1226_b\";'+cmd,max_output_tokens:n})).output)")
say('original command generated from saved strings',request)
say('separate V8 metadata (not PS table)',"{\"C90\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md\",\"fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67\"],\"C517\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\POSTJOINT_PLAN_HEADER_20261227.md\",\"b46b7e9348c1db9484a49a63c312daa02b869d0f448c5e231d336ab4f17dab80\"]}")
needle='Read-Paper27 C90 1 28;Read-Paper27 C517 1 19;'
cid=None
with session.open('rb') as s:
    for i,b in enumerate(s,1):
        if i<=29080 or b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call' not in b[:220] and b'"type":"function_call' not in b[:220]:continue
        p=json.loads(b)['payload']
        if cid is None and p.get('type') in ('custom_tool_call','function_call') and needle in p.get('input',p.get('arguments','')) and 'await eval(load(' in p.get('input',p.get('arguments',''))[:30]:
            cid=p.get('call_id')
            say('input line',i,'raw',b.decode('utf8').rstrip('\r\n'))
        elif cid is not None and p.get('call_id')==cid and 'output' in p:
            say('output line',i,'raw',b.decode('utf8').rstrip('\r\n'))
            say('output',p['output'])
            break
ck('after',sha(src.read_bytes()),sys.argv[1])
