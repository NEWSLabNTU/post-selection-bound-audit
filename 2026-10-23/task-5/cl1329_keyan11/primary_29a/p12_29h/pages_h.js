async()=>{
const id='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
let first=null
const pages=[], seen=new Set(), turns=[]
let cursor
const need=(v,s)=>{if(!v)throw Error(s)}
async function get(q){
    const req={threadId:id,...q,turnLimit:1,itemLimit:100,includeOutputs:false,maxOutputCharsPerItem:20000}
    const a=await tools.mcp__codex_app__read_thread(req)
    need(!a.isError,'read')
    const raw=JSON.parse(a.content[0].text)
    const turn=raw.turns?.[0]??raw.turn??raw
    const tid=turn.turnId??turn.id
    need((raw.threadId??raw.thread?.id??id)===id && typeof tid==='string' && Array.isArray(turn.items),'shape')
    const more=turn.nextItemCursor??raw.nextItemCursor??null
    const items=turn.items.map(o=>{
        let v={id:o.id,type:o.type}
        if(o.type==='commandExecution')v={...v,command:o.command,cwd:o.cwd,status:o.status,exitCode:o.exitCode}
        if(o.type==='fileChange')v={...v,status:o.status,changes:o.changes.map(x=>({path:x.path,kind:x.kind}))}
        if(o.type==='mcpToolCall')v={...v,server:o.server,tool:o.tool,status:o.status}
        return v
    })
    const prev=raw.page?.nextCursor??null
    pages.push({q,tid,more,prev,keys:Object.keys(raw),items})
    return {tid,more,prev}
}
for(;;){
    const q=cursor?{cursor}:{}
    const t=await get(q)
    need(!turns.includes(t.tid),'turn overlap')
    turns.push(t.tid)
    let next=t.more
    while(next){
        need(!seen.has(next),'item cursor overlap')
        seen.add(next)
        const p=await get({itemCursor:next})
        need(p.tid===t.tid,'turn mismatch')
        next=p.more
    }
    if(pages.some(page=>page.items.some(it=>it.command?.includes("Test-Path -LiteralPath 'cl1329_keyan11/primary_29a/p12_29h'")||it.command?.includes('python -B -X utf8 zero_29h.py')))){
        first=t.tid
        break
    }
    if (!t.prev || turns.length>=2)break
    cursor=t.prev
}
return {source:'Codex read_thread command/file items only; no tool outputs or messages',id,first,turns,pages}
}
