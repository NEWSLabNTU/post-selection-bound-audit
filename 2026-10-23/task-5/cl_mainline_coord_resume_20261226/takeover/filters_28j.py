from pathlib import Path
import hashlib, sys, subprocess
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
script=Path(__file__)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
check('self',sha(script),sys.argv[1])
board=script.with_name('AUX_40_DEPENDENCIES_28J.html')
check('board',sha(board),'c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c')
js=r"""
const html=require("fs").readFileSync(process.argv[1],"utf8"), vm=require("vm");
let rows=Array.from(html.matchAll(/<tr id="(.*?)" data-tag="(.*?)" data-owner="(.*?)">(.*?)<\/tr>/gs),m=>({id:m[1],dataset:{tag:m[2],owner:m[3]},textContent:m[4].replace(/<[^>]+>/g,' ')}));
let groups=Array.from(html.match(/<nav id="groups">(.*?)<\/nav>/s)[1].matchAll(/value="(.*?)"/g),m=>({value:m[1],classList:{toggle(){}}}));
let ui={who:{value:''},groups:{querySelectorAll:()=>groups},query:{value:''},total:{},reset:{}};
vm.runInNewContext(html.split('<script>').pop().split('</script>')[0],{document:{getElementById:id=>ui[id],querySelectorAll:()=>rows}},{timeout:1000});
function eq(k,o,e){console.log(k,"observed",o,"expected",e);if(o!==e)throw Error(k)}
function test(k,n){eq(k,rows.filter(r=>!r.hidden).length,n);eq("total",ui.total.textContent,"显示 "+n+" 项")}
test('all',51);
eq('buttons',groups.length,6);
for(let [x,n] of Object.entries({"入口":2,"补证":20,"前序":20,"硬停":6,"暂缓":3})){groups.find(b=>b.value===x).onclick();test(x,n)}
ui.reset.onclick();ui.who.value="Wayformer WOMD 原岗";ui.who.onchange();test("Wayformer WOMD",8);
ui.query.value="w05";ui.query.oninput();test("combined",1);eq("key",rows.find(r=>!r.hidden).id,"W05");
ui.query.value="no_such_row_28I";ui.query.oninput();test("empty",0);ui.reset.onclick();test("clear",51)
"""
r=subprocess.run(['node','-e',js,str(board)],capture_output=True)
print(r.stdout.decode('utf-8'));print(r.stderr.decode('utf-8'))
check('rc',r.returncode,0)
check('after',sha(script),sys.argv[1])
