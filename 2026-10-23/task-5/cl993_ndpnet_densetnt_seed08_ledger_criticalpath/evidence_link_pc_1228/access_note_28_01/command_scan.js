(rows)=>{
 const re={erase:/\b(?:Remove-Item|Clear-Content|Remove-ItemProperty|rm|rmdir|del|unlink|shred|truncate|erase|format-volume)\b|\.(?:unlink|Delete|rmtree)\s*\(/ig,replace:/\b(?:move-item|move|mv|rename-item|set-content|out-file|copy-item|chmod|chown|set-acl|icacls)\b|\.(?:replaceFile|move)\s*\(/ig,process:/\b(?:Stop-Process|kill|taskkill|Start-Process|Invoke-Command|scp|sftp)\b|(?:^|[\s;&])ssh(?:\.exe)?\s/ig,dispatch:/\bafter_release\s*\(|\bport\.original\s*\(|\bpython(?:\.exe)?\b[^\n;]{0,80}\bssh_log\.py\b/ig}
 let lines=['Source: this Codex turn, ordered commandExecution items through administrative attestation (no outputs). No extra filesystem search.','Check executed shell strings including quoted code and pattern text. References do not imply calls. Does not trace internal file operations of bound gate tools.','Rows 01-02 background, authority and prerequisites for scope. 03-05 local tools and scope validation. 06-22 background and tools for access mapping. 23-25 manifest, gate and receipt for execution conditions. 26-28 scope lookup and sanitized handoff verification.','Prerequisites: C4501/C4502 and 21 direct pins for scope. C3263 C1925 C3233 C3234 C3232 for five exec declarations. C3155 C3231 C3246 C3191 C3279 C3280 C3284 for implementation and retained evidence. C13 C27 C1800 C3079 C3088 C3089 for authority.','Excluded C3255 C3256 C3266 C3267 are other transport log records. No live communication status inferred. Local identifiers recorded in the private access table and original scope check. No absent named premise files observed. No remote operations.']
 if(rows.length!==28||new Set(rows.map(r=>r.id)).size!==28) throw Error('scope')
 let count=0
 rows.forEach((r,i)=>{
  if(typeof r.command!=='string'||r.command.length>=20000||r.status!=='completed'||r.exitCode!==0)throw Error('shell audit')
  let hits=[]
  for(let [k,g] of Object.entries(re))for(let m of r.command.matchAll(g))hits.push(k+'@'+m.index)
  count+=hits.length
  lines.push(String(i+1).padStart(2,'0')+' '+r.id+' len='+r.command.length+' rc='+r.exitCode+' flags='+hits.join(','))
 })
 lines.push('checked=28 expected=28 lexical_hits='+count)
 lines.push('Scope ends at attestation. Subsequent collector, audit creation and hash checks are the audit process itself. Original private files and commands remain in custody.')
 return lines.join('\n')
}