async()=>{
const id='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
const out=[]
for (const extra of [{cursor:"{\"requestedThreadId\":\"01a279ce-2ada-7b43-a86a-dfd5b1985e6f\",\"rolloutOrdinal\":105845,\"includeAnchor\":false,\"scope\":{\"kind\":\"turns\"}}"},{itemCursor:"{\"hostId\":\"local\",\"threadId\":\"01a279ce-2ada-7b43-a86a-dfd5b1985e6f\",\"turnId\":\"01a2bb7f-8aef-73f1-94a2-8b79face6bf2\",\"before\":\"{\\\"requestedThreadId\\\":\\\"01a279ce-2ada-7b43-a86a-dfd5b1985e6f\\\",\\\"rolloutOrdinal\\\":105550,\\\"includeAnchor\\\":false,\\\"scope\\\":{\\\"kind\\\":\\\"itemsByCreatedAtOrdinal\\\"}}\"}"}]){
    const a=await tools.mcp__codex_app__read_thread({threadId:id,...extra,turnLimit:1,itemLimit:100,includeOutputs:false,maxOutputCharsPerItem:10000})
    if(a.isError){text(a.content);return}
    const raw=JSON.parse(a.content[0].text)
    out.push({request:extra,keys:Object.keys(raw),turnKeys:Object.keys(raw.turn||{}),turns0Keys:Object.keys(raw.turns?.[0]||{}),single:raw.turn?.id,multiple:raw.turns?.map(q=>q.id),next:raw.turn?.nextItemCursor||raw.turns?.[0]?.nextItemCursor||null})
}
return out
}
