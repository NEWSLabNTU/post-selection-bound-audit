const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict"),crypto=require("node:crypto")
const root='cl_mainline_coord_resume_20261226/takeover/', log=[]
function read(s){let b=fs.readFileSync(root+s);log.push([s,b.length,crypto.createHash("sha256").update(b).digest("hex")].join(" "));return b.toString("utf8")}
const raw=read('AUX_BOARD_20261229_r12.html'),old=read('AUX_BOARD_20261228_r11.html')
const extract=s=>JSON.parse(s.split('type="application/json">')[1].split('</script>')[0])
const prior=extract(old).rows, records=extract(raw),header=records.map(z=>z.id)
const queue=read('records/AUX_QUEUE_29Q.tsv').trim().split(/\r?\n/).slice(1).map(v=>v.split('\t')[0])
const proof=read('records/AUX_PRIOR_29Q.tsv').trim().split(/\r?\n/).slice(1).map(v=>v.split('\t')[0])
assert.equal(records.length,87);assert.equal(new Set(header).size,87)
assert.deepEqual(records.map(r=>[r.id,r.m,r.t,r.old,r.ref]),prior.map(r=>[r[0],r[1],r[2],r[4],r[8]]))
assert.deepEqual(records.filter(r=>!['已收','主线'].includes(r.g)).map(r=>r.id),queue)
assert.equal(queue.length,51);assert.equal(proof.length,19)
assert.ok(proof.every(x=>queue.includes(x)))
assert.ok(records.every(x=>[x.w,x.st,x.n,x.a,x.d,x.b,x.s].every(k=>k.trim().length>0)))
const number=xs=>xs.length, logit=s=>log.push(s)
logit("All 87 original keys, models, titles, original statuses, references are identical and ordered. 51 unique open auxiliary IDs, 19 prior IDs, zero missing action, owner, dependency, scope or source.")
for(let m of raw.matchAll(/href="([^"]+)"/g)){assert.match(m[1],/^[a-zA-Z0-9_.\/]+$/);assert.ok(!m[1].includes("..")&&fs.existsSync(root+m[1]));}
const elements={},on={},callbacks={}
for(let [,id] of raw.matchAll(/ id="([^"]+)"/g))elements[id]={value:"",addEventListener:(evt,cb)=>{callbacks[id]=cb}}
elements.ledger.textContent=JSON.stringify(records)
const context={document:{getElementById:id=>elements[id],addEventListener:(name,cb)=>on[name]=cb}}
vm.runInNewContext(raw.split("<script>")[1].split("</script>")[0],context,{timeout:2500})
function ids(){return [...elements.body.innerHTML.matchAll(/<tr id="([^"]+)"/g)].map(k=>k[1])}
const click=opts=>on.click({target:{closest:()=>({dataset:opts})}})
assert.deepEqual(ids(),queue)
for(const [view,n] of Object.entries({"主线":12,"未结":51,"本机接续":3,"空档核对":8,"催收":5,"待前序":10,"保留":25,"已收":24,"全部":87})){
 click({view});assert.equal(ids().length,n);logit(view+" "+n)
}
for(let m of raw.matchAll(/data-pick="([^"]+)"/g)){click({pick:m[1]});assert.deepEqual(ids().sort(),m[1].split(" ").sort())}
const set=(k,v)=>{elements[k].value=v;callbacks[k]()}
elements.clear.onclick()
assert.deepEqual(ids(),header)
set("group","W");assert.equal(ids().length,25)
set("model","Wayformer");assert.deepEqual(ids(),["W04","W05","W06","W07"])
set("owner","241");assert.deepEqual(ids(),["W04","W05","W06","W07"])
set("prior","待前序");assert.deepEqual(ids(),["W06","W07"])
set("q","W07");assert.deepEqual(ids(),["W07"])
set("q","__none__");assert.equal(ids().length,0);assert.ok(elements.body.innerHTML.includes("没有项目"))
click({view:"本机接续"});assert.deepEqual(ids(),["A04","A23","A24"])
click({view:"催收"});assert.deepEqual(ids(),["A03","A05","A09","A10","A11"])
click({view:"空档核对"});assert.deepEqual(ids(),["W10","N04","N05","N06","N08","N09","N10","N12"])
elements.clear.onclick()
logit("PASS - actual inline JS in Node with simulated DOM. All 9 views, 3 shortcut buttons, query, group, model, owner, prior state, intersection, empty and reset, 5 local links. No visual browser or print check.")
let report=log.join("\n")+"\n"
fs.writeFileSync(root+"records/AUX_BOARD_29Q_VERIFY.txt",report,{flag:"wx"})
console.log(report)
console.log(crypto.createHash("sha256").update(report).digest("hex"))