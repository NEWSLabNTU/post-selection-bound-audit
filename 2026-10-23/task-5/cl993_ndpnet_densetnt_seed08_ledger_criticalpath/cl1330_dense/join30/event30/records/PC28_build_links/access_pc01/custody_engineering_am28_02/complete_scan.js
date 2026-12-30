pages=>{
const out=['Prior full own-thread command scan. Source original read_thread, itemLimit 100, turnLimit 1, includeOutputs false, maxOutputCharsPerItem 20000. Cursor chain current -> B -> engineering. Preserve failed read_thread record. No other session.']
function ck(key,x,y){out.push(key+' observed='+x+' expected='+y);if(x!==y)throw Error(key)}
const patterns={erase:/\b(?:Remove-Item|Clear-Content|Remove-ItemProperty|rm|rmdir|del|unlink|shred|truncate|erase|format-volume)\b|\.(?:unlink|Delete|rmtree)\s*\(/ig,move:/\b(?:move-item|move|mv|rename-item|set-content|out-file|copy-item|chmod|chown|set-acl|icacls)\b/ig,process:/\b(?:Stop-Process|kill|taskkill|Start-Process|Invoke-Command|scp|sftp)\b|(?:^|[\s;&])ssh(?:\.exe)?\s/ig,dispatch:/\bafter_release\s*\(|\bport\.original\s*\(|\bpython(?:\.exe)?\b[^\n;]{0,80}\bssh_log\.py\b/ig}
const roles=[[],['tool: B zero setup','premise: new ruling and receipt','premise: prior hold and baseline','tool: cause plan','premise: cause','tool: B setup preparation','premise: audit join','tool: preliminary child','tool: isolated child','tool: protected fixture','tool: static plan','premise: static all creations','premise: B setup','premise: local fixture','premise: access baselines','tool: v6 and digest rules','tool: bind script','premise: private manifest','premise: gate and receipt','tool: extract preparation','premise: controlled extract','premise: safe handoff'],['tool: A zero setup','premise: engineering order and receipt','premise: C59 C80 environment','context: discipline and authority','tool: A local binding','premise: A binding','tool: parent ACL inventory','premise: directory ACL','context: discipline','premise: original path rules','premise: custody controls','tool: A setup','premise: A first refusal','premise: traceback','premise: failing line']]
let ids=[],turns=0,failedTool=0,calls=0,hits=0
for(const k of [2,1]){
 const turn=pages[k].turns[0]
 ck('turn',turn.id,k===2?'01a2ba69-0e01-73e2-8156-0da5601434b8':'01a2ba6d-049a-7cb2-97df-bc81fbe0c2d5')
 ck('page limit',pages[k].page.limit,1)
 ck('turn complete',turn.items.at(-1).phase,'final_answer')
 ck('no continuation',!!turn.itemPage?.hasMore,false)
 ck('item count',turn.items.length,k===2?43:60)
 turns++
 let nth=0
 for(const row of turn.items){
   ids.push(row.id)
   if(row.type==='mcpToolCall'){ck('retained prior error',row.status,'failed');ck('original tool',row.tool,'read_thread');ck('original request',row.arguments.itemLimit,160);ck('original scope',row.arguments.turnLimit,2);out.push('Prior tool record '+JSON.stringify(row));failedTool++}
   if(row.type!=='commandExecution')continue
   let i=++nth;calls++
   const expected=k===2&&i===13?2:0
   ck('shell status '+row.id,row.exitCode,expected)
   ck('command complete',typeof row.command==='string'&&row.command.length<20000,true)
   let notes=[]
   for(const [name,rx] of Object.entries(patterns))for(const match of row.command.matchAll(rx))notes.push(name+'@'+match.index)
   hits+=notes.length
   out.push([k,i,row.id,roles[k][i-1],row.command.length,'hits='+notes.join(',')].join(' | '))
 }
 ck('command count',nth,roles[k].length)
}
ck('prior tool refusal preserved',failedTool,1)
ck('turns',turns,2);ck('records',ids.length,103);ck('distinct',new Set(ids).size,103)
ck('all prior commands',calls,37)
out.push('CURSORS '+JSON.stringify(pages.slice(0,2).map(p=>p.page.nextCursor)))
out.push('Complete item order '+ids.join(' '))
out.push('SCAN complete 103/103 items unique; 37/37 commands; lexical_hits='+hits)
return out.join('\n')
}