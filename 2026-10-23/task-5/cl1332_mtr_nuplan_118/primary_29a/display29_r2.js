// C3036 was verified by locate29_r2.py, which did not populate the display cache.
// Load only this same named administrative document into memory for its original line filter.
await eval(load("rd"))(load("ad29").C3036[0],false,16000)
let d={...load("step29A"),...load("ad29"),...load("srcRefs29"),...load("out29")};delete d.Core;delete d.Analysis;store("all29",d);let f=eval(load("line"));for(let k of ["C3036","C3748"])text(f(load('b:'+d[k][0]),1,42,/^\|0[1-4]_|^.*第 12665 号已|^.*逐笔对账.*核共用|^.*每步独立定稿/));text(eval(load("ftxt"))("raw_js29",50,54));text(eval(load("ftxt"))('source29',44,50));text(load("new:PLAN_NM06_28K.md").split("SUPERSEDED-OK")[0].slice(-500));text(load("gate:PLAN_NM06_28K.md")?.output.slice(-740))
