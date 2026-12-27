from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
refs={"1689":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_stop.py","13b9dfb5c595021e96b91ab1f6017d10fef3c823635bc552793f9b7bb430fb06"],"1690":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_raw.py","b257a13e2e5693247a1560f92c37306c5c236c38c768ca5e3516d625ff21f339"],"1691":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_resource_raw.txt","d5fcd10a0b33387344c1dff97544718ab157dc6bbf7c0724cfcc115cba784f52"],"1692":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_bytes.py","ec1194003dc7fdb46015ef9e80406d959031a5a9f012b05876c0d1cf17eca6c2"],"1693":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\scan_bytes.txt","dd9b4cfc322d6c09403ab0317d4784413255e9d3a10d664b018d74ba08c2c3d9"],"1694":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_cause.txt","9f38cdbc212bc15c9d99323e7b3c0344019e0b8cdc094afad03e7c3049a59f02"],"1695":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_resource_fixture.py","8036ed32acf854cab4e5ad6842fad68e6d0cb4f78c794ca08194270eb8757136"],"1696":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\bind_resource_fixture.txt","b7242d4e91382c71489b672d1332371229ee9a73dffc07a0cfc76ab43aeac585"],"1697":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\binding_raw.py","2d2e032cdf5ba3f4385e34e5f53824e5d632da3a2f836331bca6615b070dd8df"],"1698":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\binding_raw.txt","00ee59c5b1be08aec91567b4bd042e13bd0ea50229b3a06c1cb353f47897405c"]}
def source(k):
    path,digest=refs[str(k)]
    b=(root/path).read_bytes()
    ck('input '+str(k),sha(b),digest)
    return b.decode('utf8')
def save(p,s):
    b=s.encode('utf8')
    with (home/p).open('xb') as g:g.write(b)
    ck('output '+p,sha((home/p).read_bytes()),sha(b))
    say('saved',p,len(b),sha(b))
import difflib,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
before=source(1689)
why=source(1694)
after=before.replace('resource_stop','resource_finish')
lines=after.splitlines(True)
for i,line in enumerate(lines):
    if line.startswith('refs='):
        table=json.loads(line[5:])
        for k,binding in refs.items():table['C'+k]=binding
        lines[i]='refs='+json.dumps(table,ensure_ascii=True)+'\n'
    if line.startswith('helpers='):
        h=json.loads(line[8:])
        lines[i]='helpers='+json.dumps(h,ensure_ascii=True)+'\n'
        ck('helper strings unchanged',json.loads(lines[i][8:])==h,True)
after='# -*- coding: utf-8 -*-\n'+''.join(lines)
save('records/scan_resource_finish.py',after)
save('records/resource_scan.diff',''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='scan_resource_stop.py',tofile='scan_resource_finish.py',n=0)))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
