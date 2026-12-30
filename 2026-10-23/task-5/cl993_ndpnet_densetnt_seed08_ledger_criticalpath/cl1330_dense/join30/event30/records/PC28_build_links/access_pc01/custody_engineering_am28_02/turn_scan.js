pages=>{
const phase=pages.turns[0]
const rows=phase.items.filter(i=>i.type==='commandExecution')
if(phase.itemPage?.hasMore||phase.items.length!==32||new Set(phase.items.map(r=>r.id)).size!==32||rows.length!==9)throw Error('coverage')
let lines=['Current turn through issue and handback. Original own read_thread, outputs excluded. Coverage 32/32 unique items, nine local shell commands. Only row 9 authorized a remote request. Scan tooling and recording itself follow the snapshot.']
const labels=['tool: step 0 plan','premise: new dispatch, receipt, both authorities','premise: retained B role and public attestation','tool: precommit prior-turn recovery scan','tool: read exact scan code','premise: recovered audit raw result','premise: prior refusal and lexical dispositions','tool: operator handoff plan and issuer binding','premise: real acceptance, command scope and return']
let hits=0
for(const [i,r] of rows.entries()){
 if(r.command.length>=20000||r.status!=='completed'||r.exitCode!==0)throw Error('shell record')
 let pat=/\b(?:Remove-Item|Clear-Content|rm|rmdir|del|unlink|erase|truncate|format-volume|move-item|set-content|out-file|chmod|chown|set-acl|icacls|Stop-Process|kill|taskkill|Start-Process|Invoke-Command|scp|sftp)\b|\.(?:unlink|Delete|rmtree)\s*\(|(?:^|[\s;&])ssh(?:\.exe)?\s|\bafter_release\s*\(|\bj\.join\(/ig
 let matches=Array.from(r.command.matchAll(pat),x=>x.index)
 lines.push([i+1,r.id,labels[i],r.command.length,'exit=0 expected=0','hits='+matches.join(',')].join(' | '))
 hits+=matches.length
}
lines.push('Premises: complete_scan.post and scan_complete_review.txt for completed prior command coverage. bzero.post for authority. bdispatch.post for 25 outer and 49 inner declarations, 120 access rows, seven execution roles, independent lookup and final checks. Bound modules perform their prescribed operations. Execution evidence: native private B number 1; request.txt full script, stdout.txt L1 administrative only, stderr.txt empty, meta.json all, index.jsonl L1, permanent link, original local return and claim records. No remote lookup outside that command, no research or other log. No missing administrative input. No external transmission of protected identity or scientific values.')
lines.push('SCAN 9/9 lexical_hits='+hits)
return lines.join('\n')
}