async () => {
const read=async (params)=>{
 const args={threadId:'01a2747b-aabd-7103-94aa-b78314d8e14e',includeOutputs:false,itemLimit:100,turnLimit:3,maxOutputCharsPerItem:20000,...params};
 const r=await tools.mcp__codex_app__read_thread(args)
 if(!r||typeof r!=='object'||r.isError) return {fault:'response type or tool error'}
 let z=r.structuredContent
 if(!z||typeof z!=='object'){
   if(!Array.isArray(r.content)||r.content[0]?.type!=='text'||typeof r.content[0]?.text!=='string')return{fault:'missing text'}
   let b=r.content[0].text.trim()
   if(!b.startsWith('{')||!b.endsWith('}'))return {fault:'not json'}
   try{z=JSON.parse(b)}catch{return{fault:'parse'}}
 }
 if(!z||typeof z!=='object')return {fault:'not object'}
 return z
}
const ids=['01a2b882-f995-79b3-9d6e-b99c2647c73b','01a2b894-1955-75d1-80bf-df58a3c9f531','01a2b897-f374-76a0-b181-de88b504fbcd']
const self='01a2747b-aabd-7103-94aa-b78314d8e14e'
const z=await read({})
if(z.fault||z.thread?.id!==self||!Array.isArray(z.turns))return {fault:'top page type'}
const rows=[], pages=[], seen=new Set(),cursors=new Set(),extras={}
for(const id of ids){
 const start=z.turns.find(t=>t.id===id)
 if(!start||!Array.isArray(start.items))return {fault:'turn missing'}
 let list=start.items.slice(), cursor=start.nextItemCursor, nums=[list.length]
 while(cursor){
  if(typeof cursor!=='string'||cursors.has(cursor))return {fault:'cursor'}
  cursors.add(cursor)
  const p=await read({itemCursor:cursor})
  if(p.fault||p.threadId!==self||p.turnId!==id||!Array.isArray(p.items))return {fault:'item page type'}
  list=p.items.concat(list)
  nums.push(p.items.length)
  cursor=p.nextItemCursor
 }
 const begin=rows.length
 for(const a of list){
  if(a.type!=='commandExecution'){extras[a.type]=(extras[a.type]||0)+1;continue}
  if(typeof a.command!=='string'||typeof a.id!=='string'||seen.has(a.id))return {fault:'duplicate or missing command'}
  seen.add(a.id)
  const x=a.command
  const n=rows.length+1
  const cut=x.length>=20000||/\[truncated\]|\.\.\. \d+ characters truncated|…\s*\d+ chars|output truncated/i.test(x)
  const terms=[...new Set(x.match(/\b(?:remove-item|move-item|rename-item|clear-content|clear-item|set-acl|ssh|scp|sftp|rsync|erase|rmdir|del|rm|mv|cp|unlink|rmtree|chmod|chown|kill|sudo|stop-process|restart-computer|reboot|shutdown|delete|start-process|writealltext|set-content|out-file|push|os\.system|subprocess\.run|shutil\.move|os\.remove|os\.replace|write_text|write_bytes|truncate)\b/gi)||[])]
  const verbs=[...new Set(x.match(/\b(?:Get-Content|Get-FileHash|Get-Acl|Get-ChildItem|Select-String|Test-Path|New-Item|Write-OnlyNew|Invoke-CardLocalCheck|Register-CardPlan|Confirm-OwnerScope|Set-TracePre28|Invoke-Trace28|Show-Program28|open|python)\b/gi)||[])]
  const classes=[
   [1,1,'工具','new private work'],[2,6,'前提1','order, prior receipt and bindings'],[7,25,'前提1','8 administrative receipts, signed software and linkage'],
   [26,28,'前提1','in-memory adapters and examples'],[29,34,'前提1','role mapping and pre-deployment status'],
   [35,40,'前提1','addendum and three deployment records'],[41,51,'前提2','approved producer, registry and wrapper sources'],
   [52,59,'前提2','candidate and return checker'],[60,68,'前提3','two original failures, diagnosis and diff'],
   [69,79,'前提3','A5 review, observation, seven outer refusals'],[80,80,'前提4','preserved scanner incident'],
   [81,84,'前提4','new scan disposition'],[85,85,'背景','earlier local evidence index'],
   [86,200,'工具','local status projection, skill instructions and audit']
  ]
  const group=classes.find(([a,b])=>n>=a&&n<=b)
  rows.push([n,a.id,a.status,a.exitCode,x.length,cut?'CHECK':'within',group?.[2],group?.[3],verbs.join(',')||'-',terms.join(',')||'-'])
 }
 pages.push([id,nums,begin+1,rows.length])
}
return {source:self,limit:20000,pages,extras,rows}
}