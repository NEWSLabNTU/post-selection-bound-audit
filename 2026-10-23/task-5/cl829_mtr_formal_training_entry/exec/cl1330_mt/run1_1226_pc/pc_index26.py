from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])


import ast
pins={
  "shards.sh": "fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c",
  "check.sh": "d4156eb7ced0e730e43e4a3be00efc32658b6150d75872986e6ea17f97c0784c",
  "prelabel.sh": "073c7add0d7f42ab794fdb96438d614458c53e2eb39034a5674e92f3bfc2496b",
  "receipt_check.sh": "7c14c0d554f76f470a0d8dce0be74f452313442199a21eee72034341f67463b4",
  "receipt_prelabel.sh": "55c43e0bb787d72488dc295b20a6d9282048d4af77497db2981916853cfe7c47",
  "started.sh": "ff8f20cdf105aac36e83923c373735842c9d4fa7b4260f1f6c07d26ffa344930",
  "look0.sh": "aaaae4aab781844ac75ac191d31ca22f9fa2df0c9c19e6df3b4b6895c7028049",
  "look540.sh": "cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd",
  "look_all540.sh": "5abd4fbeabe68a3e02abdd0f4f2ebd5725af7bf62b1bf32e9a4f1da544ff948c",
  "single06.sh": "efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d",
  "after06.sh": "940a41ae501e946f9ee73a8c7383b84b7bb50049717ae952451b4d94e15e6f16",
  "active06.sh": "476da6f311e6566e371d672ca3bc438ddde071814454becb6c4a4e5d7eb51b50",
  "close06.sh": "7056b5b08df4c4af54b69c263926db282a6978917f5b09af6334384f359fd9e7",
  "active07.sh": "4040209770bec8c5d2b6a8dcfa1baa5b2726d35b2984580761383b236c878163",
  "close07.sh": "0548ac00f8a86a2050e955db4aed9873bd8cac6e5f2003fc8b0fd9c96408335c",
  "active08.sh": "67fa0ac56aedce648e4bda58a99ca7653240ed946f750df97e2fd807ce9d8077",
  "close08.sh": "37d625fb8a4b50df4bb96ba4c2f0e566a20295fcb400d768b45c1ba5015590d1",
  "look_all0.sh": "c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59",
  "carrier26_r2.py": "f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228",
  "compare_shards.py": "8ae97d0377c3302071df9125674d1591d954711ce07b378c046d5114280cb3a6",
  "dry26.py": "61f4f8828ee694d0a8d0af1bf89d073cb83d546957d583449f13d94dea4ecc75",
  "plan_dry26.txt": "aac6a942b7d7373d83996ae80f925fd78eca375022420734b06cf49547285dd8",
  "main_mock26.py": "1320db36292528146a54df021e47bde5cd2b1407219750b3f3f9c802e4e8758c",
  "plan_main_mock26.txt": "a36fafb654ae5d6bf67e4de2f20c0d765ab9341bb2b3d9af7867a71d24baaffa"
}
shell={k:v for k,v in pins.items() if k.endswith('.sh')}
ck('count',len(shell),18)
rows=[]
for name,pin in pins.items():
    data=(home/name).read_bytes()
    ck(name,sha(data),pin)
    rows.append((name,len(data),pin))
ck('r2 pins',ast.literal_eval(next(n.value for n in ast.parse((home/'carrier26_r2.py').read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))==shell,True)
for name in ('records/dry26.txt','records/main_mock26.txt'):
    data=(home/name).read_bytes()
    ck(name+' final','PASS' in data.decode().splitlines()[-1],True)
    rows.append((name,len(data),sha(data)))
with (home/'PC_WIRE26.tsv').open('xb') as h:
    h.write(('name\tbytes\tsha256\n'+''.join('%s\t%d\t%s\n'%x for x in rows)).encode())
for row in rows:say(*row)
say('PC_WIRE26.tsv',sha((home/'PC_WIRE26.tsv').read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
