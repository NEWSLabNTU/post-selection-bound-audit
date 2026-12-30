async()=>{
const id='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
const a=await tools.mcp__codex_app__read_thread({threadId:id,turnLimit:1,itemLimit:100,includeOutputs:false,maxOutputCharsPerItem:6000})
if(a.isError)throw Error('own administrative retrieval')
const raw=JSON.parse(a.content[0].text), t=raw.turns?.[0]??raw.turn??raw, tid=t.turnId??t.id
if((raw.threadId??raw.thread?.id??id)!==id||!Array.isArray(t.items)||typeof tid!=='string')throw Error('own record')
let found=[]
for(const e of t.items){
 if(!['userMessage','collaborationMessage','threadMessage','agentMessage'].includes(e.type))continue
 const str=JSON.stringify(e)
 const match=str.match(/转原保管岗在本批 ND_TWO_BYTES_29Q7 的同代核验结果，reference_n\.py 是 ([0-9]+) 字节，landing_pin\.py 是 ([0-9]+) 字节，两件均与独立发布锁相符，前后身份一致。/)
 if(match)found.push({item:e.id,kind:e.type,coordinator:str.includes('01a278fd-4f4d-72d1-9018-7cd1f5bd5826'),values:match.slice(1)})
}
return {id,tid,source:'current turn, exact forwarded administrative sentence only',types:[...new Set(t.items.map(e=>e.type))],more:Boolean(t.nextItemCursor??raw.nextItemCursor),found}
}
