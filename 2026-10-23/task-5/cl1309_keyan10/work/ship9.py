from context9 import *
import zipfile,hashlib,csv
if not __debug__:raise ValueError()
report=R/(sys.argv[1]+'.md')
passed=R/('CLAIMS_'+sys.argv[1]+'.txt')
assert sha(report) in passed.read_text('utf8') and passed.read_text('utf8').strip().endswith('RESULT: PASS')
refs=list(csv.DictReader((W/(sys.argv[2]+'.refs')).read_text('utf-8-sig').splitlines(),delimiter='\t'))
headers=['code','claim','absolute_path','bytes','sha256','status','archive_member']
index=R/'INDEX_CL1309.tsv'
archive=R/'CL1309_20261216.zip'
rows=[headers]
active={
 'YA00':'负责人本轮原令','YA09':'负责人对 a02 一次替代的原话','YU10':'负责人对 241 整机维护的原话','YA07':'a02 有效申请 r2，范围限第 14–20 行','YA08':'a02 申请相邻核验','XM23':'原科学与分域边界，a01 停用','XM24':'原申请文档核验',
 'YB00':'a02 本次原端整链','YB01':'a02 本次包清单','YV12':'a02 最终独审，仅 CPU','YV13':'CPU 独审相邻核验','YB27':'启动回执，无终态效力','YB28':'启动相邻核验',
 'YG12':'下游描述符补丁当前八文件版本，本机静态','YG14':'本机元数据提供方法，未部署','YV18':'描述符补丁独审','YV19':'描述符独审相邻核验','YV22':'元数据提供方法独审','YV23':'元数据提供方法独审相邻核验',
 'YH11':'原端 HP 对接候选','YH13':'有效 PC 对接 r2，未激活','YH14':'PC 对接差异','YH17':'PC 差异技术复核',
 'YU04':'原 MTR 06 许可','YU05':'原 MTR 06 单行入口说明，禁止重复发原部署','YU06':'原单行入口文档核验','YU07':'原 MTR 06 锁内接续','YU08':'原 MTR 06 逐窗提交','YU19':'本机行政回执核验脚本',
 'YK08':'K31 同次汇总候选 r2','YK09':'正文双基线汇总候选 r2','YK10':'相对父版差异','YK11':'DenseTNT 可选适配，未套用','YK12':'适配后预期摘要，未启用','YK13':'构造算术对照','YD05':'118 规划，放卡后重测','YT15':'原 14:43 估时，241 以本轮最后快照和维护为准',
 'XW43':'WF-T 实收后分项申请','XW44':'分项申请相邻核验','YW03':'科学文本准确版本，未签前不生效','YW00':'WF-T 本机验收','YA01':'上轮总报，限历史参考',
 'YF00':'a02 原端行政收货','YF01':'收货指令留档，不得重发','YF02':'收货原始记录','YF03':'维护前最后只读快照','YF04':'快照命令','YF05':'快照时间与退出凭据',
}
include=set('YA07 YA08 YH13 YH14 YK08 YK09 YK10 YK11 YK12 YK13 YD05 YT15 YG14'.split())
links={}
def add(key,claim,path,role,upload=False):
    assert path.is_file() and path.resolve().is_relative_to(T.resolve())
    name=path.relative_to(R).as_posix() if upload else ''
    if upload:
        assert name not in links
        links[name]=path
    rows.append([key,claim,str(path),path.stat().st_size,sha(path),role,name])
add('REPORT','-',report,'本轮有效总报',True)
add('GATE','-',passed,'总报相邻核验，与执行权限分列',True)
for item in refs:
    k=item['code']
    path=Path(item['path'])
    assert identify(k)==path and sha(path)==item['sha256'],k
    add(k,item['claim'],path,active.get(k,'原始凭据或历史依赖，非新签发'),k in include)
assert include.issubset({row[0] for row in rows})
assert not archive.exists() and not index.exists()
tab(index.name,rows)
links[index.name]=index
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
    for name,path in links.items():z.write(path,name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and set(z.namelist())==set(links)
    for name,path in links.items():assert z.read(name)==path.read_bytes()
print('entries',len(rows)-1,'zip',len(links))
for p in (archive,report,passed,index):print(p.name,p.stat().st_size,sha(p))
