import fitz, sys, hashlib, re
from pathlib import Path
def sha(data):
    return hashlib.sha256(data).hexdigest()
here=Path(__file__).resolve().parent
pdf=here/'P12_WOMD_29A_APPROVAL.pdf'
assert not pdf.exists()
base=here/'P12_WOMD_29A_EVIDENCE.md'
assert sha(base.read_bytes())=="7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e"
for fp,h in [["cl1329_keyan11/primary_29a/shared/shared_target.py","1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"],["cl1329_keyan11/primary_29a/shared/records/verify_shared.txt","763541d8fef1f5a1627179cf468628a7122fd389b759a8a0ef14f1f77f0fc9f0"]]:
    assert sha(Path(fp).read_bytes())==h
doc=fitz.open()
p=doc.new_page(width=595.28,height=841.89)
doc.set_metadata({'title':'P12 | WOMD 四格原域演练审批单','author':'主线统筹','subject':'仅限模拟目标，按格分开核发'})
def c(x):
    return tuple(z/255 for z in bytes.fromhex(x))
ink=c('132f43'); body=c('233e50'); teal=c('006C62'); pale=c('e6f5f0')
muted=c('486273'); rule=c('cfdbdd');gold=c('8c4d08')
fonts={}
for key,file in [('reg','msyh.ttc'),('bold','msyhbd.ttc'),('mono','consola.ttf')]:
    path='C:/Windows/Fonts/'+file
    f=fitz.Font(fontfile=path)
    fonts[key]=f
    p.insert_font(fontname=key,fontbuffer=f.buffer)
def box(x,y,w,h,col):
    p.draw_rect(fitz.Rect(x,y,x+w,y+h),color=None,fill=col)
def tx(x,y,s,size=10,color=body,k='reg',w=521):
    f=fonts[k]
    while f.text_length(s,fontsize=size)>w and size>7.6:
        size-=0.1
    p.insert_text((x,y),s,fontsize=size,fontname=k,color=color)
def bar(y,n,title):
    tx(36,y,n,11.5,teal,'bold')
    tx(62,y,title,12.3,ink,'bold')
def line(y):
    box(36,y,523,.65,rule)
box(0,0,595.3,5,teal)
tx(36,34,'P12   /   WOMD     ·     机制复用',10,teal,'bold')
tx(403,34,'2026.12.29     /     送批稿    01',9,muted,'bold',155)
tx(35,68,'四格原域演练审批单',24,ink,'bold')
tx(415,66,'待批   ·   原域未启动',11,gold,'bold',142)
box(36,83,523,57,pale)
tx(47,103,'请批四格各一次，逐格具备条件后独立启动。每格 06、07、08 三颗同批，只用模拟目标。',10.8,teal,'bold',500)
tx(47,124,'原保管岗在原域只读已核无标签成员。禁止真值、混存件、旧示范及私表。MTR 另案。',10.1,body,'reg',500)
bar(167,'01','每格用什么，启动前还要确认什么')
box(36,179,523,24,ink)
for x,s in [(44,'模型与主视图'),(152,'本次范围及原程序线索'),(355,'原岗须补的证据')]:
    tx(x,195,s,9.3,(1,1,1),'bold')
rows=[
 ('AutoBot','正式 F0','dev35 发行链。窗键、折、偏移及','原动作行，按类别取合法替换。','核各颗实际清单、首选轨迹和原特征。','动作编号本身不能还原坐标。'),
 ('NDPNet','F0-29','CL1257 候选。核 T1 槽、外池和','替换顺序，剔除删除及 O 操作。','核实际部署、配置、首颗接收号，','证明历史与预测已独立于评分文件。'),
 ('Wayformer','正式 F0','b7 布局。核有效槽、外池及物理','动作序。按原程序重建选择器。','核装入版本、实际成员与独立收讫。','不用增量是否为零推断出手。'),
 ('DenseTNT','F0-29','统一 B 账本。沿 T1 排列，只由','原保管岗接入，禁用旧替代流。','核写端、账版、成员及特征同源。','不得调用会预约真值的原正式入口。')]
for i,row in enumerate(rows):
    y=203+44*i
    if i%2:box(36,y,523,44,c('f3f7f8'))
    tx(44,y+18,row[0],10.4,ink,'bold',101)
    tx(44,y+33,row[1],9,teal)
    for x,j,w in [(152,2,195),(355,4,198)]:
        tx(x,y+18,row[j],9.6,body,'reg',w);tx(x,y+33,row[j+1],9.6,body,'reg',w)
line(379)
bar(405,'02','统一演练方法和程序版本')
tx(36,425,'以首读绑定的原折、主视图、合法菜单和既有预测为准。每格跑空白、仅修正、仅位移、两者都有。')
tx(36,442,'同窗同世界三颗共享一个目标。校准、示范与拟合只用本轮模拟，再按原支持和抽号跑全链。')
tx(36,459,'按原 28E 分低三层和其余七层，逐颗及合并列模仿降幅、戊/甲、丁、F−V。分母非正不报比。')
tx(36,476,'执行主文第五版、补充 01、02 第九版、03 第十六版，冲突从签字附页。限科研（11）和各原保管岗。',9.6)
box(36,487,523,49,c('f2f6fa'))
tx(44,504,'合成基线    book16  65733894    /    accept16  2c512d77    /    学生 28C  e4814ed4',9.2,ink,'bold',506)
tx(44,522,'接入 29A    p12_bridge  d812df36    /    shared_target  1d8c5994    /    verify29  d61deb92',9.2,ink,'bold',506)
bar(560,'03','不读真值的证据与限制')
tx(36,581,'已核本机',10.2,teal,'bold')
tx(99,581,'96 个三窗合成用例、10 个拒例均符合预期。拒收外来账本、示范、目标和混存误差列。',9.7,body,'reg',459)
tx(99,598,'另验 32 组三颗共用目标和 6 个拒例。单颗装载只见程序、目录和缓存探查。两次调用期',9.7,body,'reg',459)
tx(99,615,'所监测的 Python 打开事件为零。该证据只覆盖本机样例，不能证明服务器实况。',9.7,body,'reg',459)
tx(36,638,'原域开前',10.2,teal,'bold')
tx(99,638,'先核程序树、配置、输入名单、原折及分离凭据。无标签必须落实到整个成员，不能先开',9.7,body,'reg',459)
tx(99,655,'混存文件再选列。核共同目标、一般二维联合求解和原域读取器的版本后才可发令。',9.7,body,'reg',459)
tx(36,678,'原域交回',10.2,teal,'bold')
tx(99,678,'按格核实开件清单与准入名单、真值入口调用和预约均为零、访问计数前后不变，附退出',9.7,body,'reg',459)
tx(99,695,'及验收回执。任一越界或不明即停该格。仅交获准汇总与行政状态，逐窗与身份留原域。',9.7,body,'reg',459)
box(36,711,523,55,pale)
tx(47,731,'批复范围仅限上述模拟演练。真实首读重现、二次读真值、评分和新增留存均不在内。',10.3,teal,'bold',501)
tx(47,751,'若只缺签收且可独立验明内容，列证交本人决定。程序或输入无法隔离的格保持未启动。',9.7,ink,'reg',501)
line(784)
tx(36,800,'证据索引   P12_WOMD_29A_EVIDENCE.md    /    摘要为 SHA-256 前八位，单颗核验记录见索引。',8.5,muted,'reg',521)
tx(36,817,'索引   '+sha(base.read_bytes())[:12]+'     /     共同目标补证    shared/records/verify_shared.txt    763541d8',8.7,muted)
tx(523,817,'1 / 1',9,teal,'bold')
doc.subset_fonts()
doc.save(str(pdf),garbage=4,deflate=True)
doc.close()
print('PDF',pdf.name,sha(pdf.read_bytes()),pdf.stat().st_size)
