from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)


import re,ast
# Current Codex tool messages transcribed by command class; no other sessions.
events=[
 'Get-Location; Get-Content research-core/SKILL.md research-analysis/SKILL.md',
 'Get-Content CLAIMS_DISPATCH_AUX_RECEIPT_CHECK_28B.txt head+tail',
 'Get-Content DISPATCH_AUX_RECEIPT_CHECK_28B.md head; Select-String named R16 bindings',
 'Test-Path; apply_patch Add File; Get-FileHash zero28b.py',
 'python -IB -X utf8 zero28b.py',
 'Test-Path; apply_patch Add File; Get-FileHash DERIVE_28B.txt locate28b.py',
 'python -IB -X utf8 locate28b.py',
 'Test-Path; apply_patch Add File; Get-FileHash CAUSE_28B.txt delta28b.py',
 'python -IB -X utf8 delta28b.py',
 'python -IB -X utf8 readback16_28b.py',
 'Get-Content ENVIRONMENT.md README_v6.md; Select-String commit_gate.py',
 'Test-Path; apply_patch Add File; Get-FileHash audit28b.py',
 'python -IB -X utf8 audit28b.py']
wrappers=["async(name,body)=>{let f=load('rDir')+'/'+name; let t=await tools.exec_command({cmd:\"Test-Path -LiteralPath '\"+f+\"'\"});if(t.output.trim()!=='False'){text(t);return}let x=await tools.apply_patch(\"*** Begin Patch\\n*** Add File: \"+f+\"\\n\"+body.trimEnd().split(\"\\n\").map(s=>\"+\"+s).join(\"\\n\")+\"\\n*** End Patch\");if(x?.error){text(x);return}let h=(await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+f+\"').Hash\"})).output.trim().toLowerCase();store(\"src_\"+name,body);store(\"sha_\"+name,h);text([name,h])}","async(name,n=5500,args=\"\",stem=\"\",short=false)=>{let f=load(\"rDir\")+'/'+name;let rel='records/'+(stem||name.replace('.py','.txt'));let log=load(\"rDir\")+'/'+rel;let h=load(\"sha_\"+name);let z=await tools.exec_command({cmd:`$ErrorActionPreference='Stop';$f='${f}';$log='${log}';$h='${h}'; $pre=(Get-FileHash -LiteralPath $f).Hash.ToLowerInvariant(); if($pre -ne $h){throw 'pre'};if(-not (Test-Path -LiteralPath (Split-Path -Parent $log))){ New-Item -ItemType Directory -Path (Split-Path -Parent $log)|Out-Null };if(Test-Path -LiteralPath $log){throw 'occupied'};$o=& python -IB -X utf8 $f ${args} 2>&1;$rc=$LASTEXITCODE; $post=(Get-FileHash -LiteralPath $f).Hash.ToLowerInvariant();$lines=@(\"pre observed $pre expected $h\")+@($o|ForEach-Object {$_.ToString()})+@(\"post observed $post expected $h\",\"exit observed $rc expected 0\"); $s=[IO.File]::Open((Join-Path (Get-Location).Path $log),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write);try{$b=[Text.Encoding]::UTF8.GetBytes(($lines -join [char]10)+[char]10);$s.Write($b,0,$b.Length)}finally{$s.Dispose()};$lines;(Get-FileHash -LiteralPath $log).Hash; if($pre -ne $post){throw 'post'};exit $rc`,max_output_tokens:n});store(\"raw_\"+rel,z.output);text(short&&z.exit_code===0?z.output.slice(-660):z);if(z.exit_code===0){let pin=z.output.trim().slice(-64).toLowerCase();store('sha_'+rel,pin)}}"]
pins={"zero28b.py":"01bee47ebc3496d50637a7fc04e7adee580e803fe88425267e03983bb8acc038","records/zero28b.txt":"6f34a9afaeccb9cbb99cfa88cf5a26e5f5f57193ce45c6d51fb42491f6685851","DERIVE_28B.txt":"96c6e4525fe9f49d830ea9400fa592b13f0a6a41ac234d0b74517b07a246c08d","locate28b.py":"2c83f72e343e502b2bbccc37237ec11df89efe020a86a70de32f49b9e1b900d6","records/locate28b.txt":"02a2daa18b28b42885dc359375fd1c36a7a25bc8443c56fc7590af2f8826e2da","CAUSE_28B.txt":"55c56777e17e9c90e27312023cbc68b2c2536e8ef0afd2569082deb42822554b","delta28b.py":"7bf03ede19255aee85b4f402a24339926ad46980c645f289c3be38201a03d4ce","records/delta28b.txt":"8fbe0b4f52dc281caf0568ba25e2729cb09b94dfc44f3f30fd716cf39ff5d932","records/readback16_28b.diff":"c2cfbf459f9fc47223146473853a6e4ecc2225eec69f41c38877623ea63867ee","readback16_28b.py":"5535412e5da8d36a86773f0a2a9f3f756e8baf85829f0c6a3072512eb52dc9a8","records/readback16_28b.txt":"bf97588ec15aa017fbd13ad2d5ec4273097d477994b2e5a068d7f68d54e65174","receipt16.py":"464a03783baf0cb6e13ac67f8be369eeabc41d31aa95767757e1b4f9513fad4d","records/launch16.txt":"daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7","readback16.py":"0d68f8ec7321641e5edfe7cada466946cdf7a0a4aecbce1946241117567a3d41","book16.py":"6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83","account16.py":"0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde","PLAN_R16.tsv":"bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097","records/first16.txt":"6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f","records/readback16.txt":"211e2045ca86e67245626a6f40c22f2abd981975d43a20566a908026a0c8af9b","records/tables16.json":"2ac91cfe64459d3d69adf3accc57c34b4dd6b3080bf9598ba52def8ed5d8f29b"}
order=pair(A/'DISPATCH_AUX_RECEIPT_CHECK_28B.md','89f9ca488ff25ebc3fafd6839763c7249b3c70a6f616b5e477b5e56fb31e96b2','ca76cfe49feb6c675cb4b9ca1503634796e72a85e934fa5787e19be50c988a03')
print('Source: this 28B turn only, visible Codex calls normalized manually, actual run templates and script bytes; no session archive, no other thread.')
for k in [13,172,27,1800,181,183,187,189,220,222,223,224,225]:
    _,_,src,h=next(l for l in order if l.startswith('C'+str(k)+' | sha | ')).split(' | ')
    role={13:'背景',172:'背景',27:'前提0',1800:'前提0',181:'前提2',183:'前提2',187:'背景',189:'前提0',220:'前提1',222:'前提1,2',223:'前提1',224:'前提2',225:'前提1,3'}[k]
    print(role,src,h,'zero28b')
print('前提0 original and 28B dispatch plus adjacent CLAIMS paired and pinned in records/zero28b.txt')
print('工具 skills release07 installed SKILL.md as named in records/zero28b.txt; cl635_skills_release_active/ENVIRONMENT.md; cl958_reviewer_tools_v6/r3/{README_v6.md,commit_gate.py,review_rules.py}')
print('工具 audit28b.py + records/audit28b.txt; manual tail after cutoff: new report, v6 via receipt16.py --expect-sha, adjacent CLAIMS and records/gate28b.txt. Final status only in returned receipt.')
for l in (D/'records/first16.txt').read_text(encoding='utf8').splitlines():
    if l.startswith('created mock_'):
        _,k,h=l.split()
        pins['records/'+k]=h
for k,h in pins.items():
    role='前提3'
    if k=='receipt16.py':role='工具'
    if k in ('zero28b.py','records/zero28b.txt'):role='前提0'
    if k in ('account16.py','book16.py','readback16.py','locate28b.py','DERIVE_28B.txt','records/locate28b.txt','records/tables16.json'):role='前提2'
    if k in ('records/launch16.txt','records/first16.txt','records/readback16.txt','PLAN_R16.tsv'):role='前提1'
    ck(role+' '+k,hashlib.sha256((D/k).read_bytes()).hexdigest(),h)
print('Producer: earlier launch16 -> accept16 -> recorded mocks/tables. This turn sha only on mock files via amended reader. No server command, SSH record, expected missing input, or orphan claim for 0-3.')
print('Commands and original scan')
bad=re.compile(r'(?i)(?:^|[\s;/|])(?:rm|mv|del|rmdir|rd|erase|rename|remove-item|move-item|clear-content|set-content|out-file|ssh|scp|kill|stop-process|git\s+(?:push|clean|reset))\b|(?:^|\s)>{1,2}\s*(?!&)')
for i,line in enumerate(events+wrappers):
    print('CMD',i+1,line)
    for m in bad.finditer(line):print('review match',m.group())
for name in ['zero28b.py','locate28b.py','delta28b.py','readback16_28b.py','audit28b.py','receipt16.py']:
    tree=ast.parse((D/name).read_text(encoding='utf-8-sig'))
    for v in ast.walk(tree):
        if isinstance(v,ast.Call) and isinstance(v.func,ast.Attribute):
            if v.func.attr in ('open','write','write_text','write_bytes','run','Popen','system','unlink','remove','rename','replace','rmdir','move','rmtree','kill','send_signal'):
                print('manual review',name,v.lineno,ast.unparse(v)[:132])
print('Manual: bytes.replace builds a new byte string. Both delta outputs use xb. Run wrapper uses CreateNew, no shell overwrite. receipt16 uses v6 on new document only. No deletion, process control, network or legacy execution requested.')
lines=(D/'records/readback16_28b.txt').read_text(encoding='utf8').splitlines()
errors=[float(s.split(' observed ')[1].split()[0]) for s in lines if ' max deviation observed ' in s]
ck('support blocks',len(errors),36)
ck('withheld blocks',lines.count('student state observed withheld expected withheld'),36)
print('maximum observed',max(errors),'expected <=1e-9')
ck('exit',lines[-1],'exit observed 0 expected 0')
print('RESULT: PASS')
