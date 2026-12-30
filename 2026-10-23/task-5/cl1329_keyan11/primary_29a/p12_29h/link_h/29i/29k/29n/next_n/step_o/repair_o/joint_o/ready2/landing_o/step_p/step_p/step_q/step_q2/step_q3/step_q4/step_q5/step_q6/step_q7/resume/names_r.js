async()=>{
const id='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
let cursor,seen=new Set(),picked=[],turns=0,commands=0
const onlyAdm=/\bcl1268[\w.-]*(?:[/\\]+[\w.-]+){0,9}[/\\]+[\w.-]+\.(?:md|tsv|txt)\b/ig
const tokens=/\b(?:cl1268[_\w.-]+|(?:HANDOFF|TAKEOVER|HANDOVER|DELIVERY|BRIEF|REPORT)\w*1268\w*\.md)\b/ig
const ban=/private|truth|restricted|sealed|label|password|secret|\.json|ssh_log|stdout|stderr|拒件/i
function pointer(tid,o,s){
 if(!s||!/cl1268|1268\w*\.md/i.test(s))return
 const names=[...new Set([...(s.match(onlyAdm)||[]),...(s.match(tokens)||[])])].filter(v=>!ban.test(v))
 if(names.length)picked.push({tid,item:o.id,names:names.map(v=>v.replace(/\\+/g,'/'))})
}
let page=0
for(;page<22;page++){
 const req={threadId:id,turnLimit:8,itemLimit:100,includeOutputs:false,maxOutputCharsPerItem:6000,...(cursor?{cursor}:{})}
 const a=await tools.mcp__codex_app__read_thread(req)
 if(a.isError)throw Error('own pointers')
 const raw=JSON.parse(a.content[0].text)
 if((raw.threadId??raw.thread?.id??id)!==id)throw Error('own thread')
 for(const t of raw.turns??[raw.turn??raw]){
    const tid=t.turnId??t.id
    if(!tid||!Array.isArray(t.items))continue
    turns++
    for(const it of t.items){
       if(it.type==='commandExecution'){commands++;pointer(tid,it,it.command)}
       if(it.type==='agentMessage'||it.type==='userMessage')pointer(tid,it,it.text??JSON.stringify(it.content??''))
    }
 }
 cursor=raw.page?.nextCursor??null
 if(picked.some(p=>p.names.some(v=>/\.md$/i.test(v)))||!cursor||seen.has(cursor))break
 seen.add(cursor)
}
return {source:'own Codex session, CL1268 administrative document name pointers only. No historical receipt contents, tool outputs, external threads or station.',id,turns,commands,batches:page+1,picked,earlier:!!cursor}
}
