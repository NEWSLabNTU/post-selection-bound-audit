async()=>{const buf=[],put=x=>buf.push(x);
for(const i of [4140,4114,4116,4115,4130]) if(typeof load('read24_'+i)!=='string')await eval(load('read24'))(i)
let s=(i,f=1,e=5000,rx=null)=>put(eval(load('absafe'))(load('read24_'+i).split('\n').map((l,j)=>j+1+' '+l).slice(f-1,e).filter(l=>!rx||rx.test(l)).join('\n')))
put([4140,load('ref')[4140][1]]);s(4140,1,1500,/^(\d+) (def |class |import |from )/);s(4114,1,48);s(4116,1,45);s(4115,1,55);s(4130,277,291);put(load('D24'));put(load('ref')[4104]);put(load('ref')[4105]);return JSON.stringify(buf,null,1)}
