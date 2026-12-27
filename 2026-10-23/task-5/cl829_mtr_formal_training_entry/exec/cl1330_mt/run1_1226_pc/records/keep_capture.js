async()=>{
const threadId="01a2747b-2e5c-7e52-aacc-9b289c34a491",o={threadId,includeOutputs:false,includeTurns:true,itemLimit:100,maxOutputCharsPerItem:16000,turnLimit:1}
let raw=await tools.mcp__codex_app__read_thread(o)
if(raw.isError!==false){text("stop API");return}
let p=JSON.parse(raw.content[0].text)
if(p.thread?.id!==threadId||!p.turns?.[0]?.id){text("stop thread");return}
let t=p.turns[0],turnId=t.id,events=[]
while(true){
if(!Array.isArray(t.items)){text("stop items");return}
events=t.items.filter(x=>["commandExecution","fileChange"].includes(x.type)).concat(events)
if(t.nextItemCursor===null)break
raw=await tools.mcp__codex_app__read_thread({...o,itemCursor:t.nextItemCursor})
if(raw.isError!==false){text("stop next");return}
t=JSON.parse(raw.content[0].text)
if(t.threadId!==threadId||t.turnId!==turnId){text("stop scope");return}
}
text([turnId,events.length,events.filter(x=>x.type==="commandExecution").map(x=>x.exitCode)])
await eval(load("add26"))("records/keep_actions.json",JSON.stringify({threadId,turnId,events},null,2))
}
