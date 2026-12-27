"""Read only local, archived administrative records, code and existing aggregate tables."""
from pathlib import Path
import hashlib,json,csv,re
from datetime import datetime as dt
d=Path(__file__).resolve().parent
S=list(csv.DictReader((d/'SOURCES_CL1278_ENV_r2.tsv').read_text('utf8').splitlines(),delimiter='\t'))
def get(i):
    p=d.parent/S[i-1]['path_T5']; b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==S[i-1]['sha256'],p
    return b.decode('utf-8-sig')
def lines(i):return get(i).splitlines()
def tab(i):return list(csv.DictReader(lines(i),delimiter='\t'))
def obj(i):return json.loads(get(i))
def num(i,s):return next(j for j,t in enumerate(lines(i),1) if s in t)
def line(i,j):return lines(i)[j-1]
def part(i,j,rx):return re.search(rx,line(i,j))[1]
def write(name,rows):
    with (d/(name+'.tsv')).open('x',encoding='utf8',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
A=[['模型/域','种子','数字或路径','前向主机','版本证据','计算精度/约束','批放置','共同来源与缺项','记录与一基行号（见 SOURCES）']]
B=[['模型/域','种子','指标','记录值或推算','单位','依据']]
def metric(model,seed,k,x,u,source):B.append([model,seed,k,x,u,source])
def add(*a):A.append(list(a))
seeds=['06','07','08']
# Main comparisons reuse predictions; they are not three independent forwards.
for t,s in enumerate(seeds):
    r,v=10+t,13+t
    R,V=obj(r),obj(v); a=R['adapter_env'];rt=R['bindings']['runtime']; f=a['identity']
    assert f['checkpoint_sha256']==V['adapter_env']['identity']['checkpoint_sha256']
    h=part(6 if t<2 else 7,3,r'(241)');b=part(8 if t<2 else 61,23,r'BATCH = (\d+)')
    fw='F卡 '+a['device_uuid_formal'][:12]+' R卡 '+a['CUDA_VISIBLE_DEVICES'][:12]
    ver=f"R运行 Python {rt['python']} Torch {rt['torch']} CUDA {rt['cuda']} cuDNN {rt['cudnn']} NumPy {rt['numpy']}"
    prec=f['matmul_precision']+' deterministic='+str(f['deterministic'])
    src=f"C0{6 if t<2 else 7}:3, C{8 if t<2 else 61:02d}:23,145 C09:77-89 C{r}:12-37,48,{num(r,chr(34)+'max_abs_traj_xy30_m')} C{v}:{num(v,chr(34)+'passed')} C16:9-23"
    add('AutoBot/WOMD',s,'W1 W2 W3 W4 / F0，R V',h,ver+'，F版本需直接绑定',prec,'窗内连续≤'+b+'，尾批实际长；R '+str(R['batch_size']),fw+'，跨行号或批长；F原进程全版本与后处理待核',src)
    metric('AutoBot',s,'R max30；V相等窗数',f"{R['max_abs_traj_xy30_m']*1000:.9f} / {V['counts']['equal']}","mm / 窗",src)
for j in range(19,23):
    a=line(16,j).split('|');metric('AutoBot','联合',a[1].strip()+' '+a[2].strip(),a[3].strip(),'mm','C16:'+str(j))
for j in range(32,35):
    a=line(17,j).split('|');metric('AutoBot','联合','k='+a[1].strip()+' 相对N6 / 相对F0',a[2].strip().split()[0]+' / '+a[5].strip().split()[0],'mm','C17:'+str(j))
for t,s in enumerate(seeds):
    f=obj(88+t);m=f['child'];assert m['checkpoint_sha256']==obj(10+t)['adapter_env']['identity']['checkpoint_sha256']
    src=f'C{88+t}:8-16,46-60 C91:2-30,190-196 C92:14,100 C93:96-110,119-132 C94:11-13,26-31,99 C17:32-34'
    add('AutoBot/WOMD',s,'多对象 k='+','.join(line(17,j).split('|')[1].strip() for j in (32,33,34))+' 与 N6 / F0、分档',part(94,26,'(241)'),'复现进程 Torch '+m['torch']+' CUDA '+m['cuda'],m['matmul_precision'],'逐窗组合≤'+part(92,14,r': (\d+)')+'，顺序依组合','复现对原账 '+str(f['scenes_bitwise'])+'窗相等；不能倒证正式子进程每一版本',src)
    j=61+58*t;v=part(99,j+18,r'"torch":"([^"]+)"')
    add('AutoBot/nuPlan',s,'开发原账','241','Torch '+v+'，CUDA '+part(98,132+18*t,r'"cuda": "([^"]+)"'),part(99,j,r'matmul-precision (\w+)'),'≤'+part(99,j,r'batch-size (\d+)'),'开发记录，留出端另核',f'C98:{126+t*18}-{136+t*18} C99:{j}-{j+18}')
add('AutoBot/nuPlan','三颗','留出单对象和多对象','241（应用入口）','待补留出进程','待补','待补','入口不能证明每窗前向，未放行下一次读取','C18:53 C17:52-56')
b=obj(91)['pooled']['all_combinations']
metric('AutoBot/WOMD','三颗','组合摆放差 max / 首选变化（抽查）',str(b['max_mm'])+' / '+str(b['top1_mode_changes']),'mm / 次','C91:190-196 C94:99')
for t,s in enumerate(seeds):
    q=19+t
    ver=part(q,30+(t==1),r'"torch": "([^"]+)"')
    prec=part(22,19,r"precision\('([^']+)'\)")
    batch=part(23,1,r'batch (\d+)')
    hos=part(26,83,r'10\.4\.42\.(241)')
    src=f'C{q}:{30+(t==1)} C22:19,72,97 C23:1 C24:55-71,139 C25:7,29 C26:73-83 C72:11-18,42-54'
    add('Wayformer/WOMD',s,'主账 / 证书 / 零幅与曲线',hos,'预检 Torch '+ver,'float32/'+prec,'逐窗≤'+batch+'，尾批不补；证书1','候选行号不同，预检版本不能代替每个分片实际加载版本；08后链待齐',src)
    if t<2:
        R=json.loads(line(25,29)[5:])['R'] if t else {'max_abs_xy_m':float(part(24,61,r': ([.e+\-\d]+)'))}
        metric('Wayformer/WOMD',s,'R max30',R['max_abs_xy_m']*1000,'mm',src)
    z=line(27,26+t).split('|')
    metric('Wayformer/nuPlan',s,'142 对 243 子集，原表坐标最大差',float(z[3])*1000,'mm','C27:'+str(26+t))
for t,s in enumerate(seeds):
    tx=get(95+t).replace(chr(92)+chr(34),chr(34))
    v=re.search(r'"torch":\s*"([^"]+)"',tx)[1];prec=re.search(r'"precision":\s*"([^"]+)"',tx)[1]
    add('Wayformer/nuPlan',s,'开发正式与证书、留出候选','142（开发前向）/241（拟合准备）','A100 MIG，Torch '+v,prec,'正式≤128 / 证书1','06表头，07/08调查记录；243只作对照；留出未开','C27:6,18,26-28,36-42 C28:11-15 C63:7-10 C95:1 C96:446-449 C97:429-435')
F=tab(29);pair=tab(30);times=tab(40)
for k,s in enumerate(seeds):
    x=obj(31+k)['model'];assert x['run_identity']==F[k]['run_identity']
    h=F[k]['host']; obs=[r for r in pair if r['seed']==s];assert all(h==r['formal_host'] for r in obs)
    src=f'C29:{k+2} C{31+k}:1 C30:2-6 C36:2 C37:10,17,23 C62:282-302'
    add('MTR/WOMD',s,'W1-W4 F 与 C',h+' / '+','.join(p['single_host']+'×'+p['windows']+'窗' for p in obs),'F Torch '+x['torch'],x['matmul_precision'],'F窗内≤128 / C1','F行号与批长可变，C另证，'+('跨机' if any(h!=o['single_host'] for o in obs) else '同机')+'；精度未决',src)
    metric('MTR/WOMD',s,'原F/C首选变化 / 有序六 / 六路集合', ' / '.join(str(sum(int(o[k]) for o in obs)) for k in ['top_change','kept_change','kept_set_change']),'动作',src)
    for o in obs:
        n=pair.index(o)+2
        add('MTR/WOMD',s,'证书来源 '+o['windows']+'窗',o['single_host'],('Torch '+obj(34+obs.index(o))['model']['torch'] if k==2 else '分片版本未独证'),obj(34+obs.index(o))['model']['matmul_precision'] if k==2 else '分片未独证','1','不可用合并目录名代替生产机',f'C30:{n} C34:1 C35:1 C36:2-19')
for j,t in enumerate(times,2):
    if t['seed']=='both' and t['group']=='all':
        metric('MTR/WOMD','每颗','推算全量 '+t['precision']+' batch '+t['batch'],float(t['ms_per_action'])*3150786/3600000,'卡时','C40:'+str(j)+' ms/action ×3150786÷3600000')
add('MTR/WOMD','三颗','零幅、噪声及曲线','逐段，08末两段241对139','不可借主账补','逐段未齐','原零幅有不同尾批','跨机，08两段暂缓；位置表不证明运行机','C73:2-37 C84:12,35-36 C33:1')
add('MTR/nuPlan','训练','未作成论文配对','待推理','待推理','未定','待推理','不能从WOMD外推','C62:282-298')
for t,r in enumerate(tab(41)):
    seed=r['seed'][-2:]
    host=re.search(r'_(\d{3})_',r['launch'])[1]
    src=f'C41:{t+2} C42:24 C43:6,13 C47:79-85 C69:11-12,21 C45:28-41'
    add('NDPNet/WOMD',seed,'W1-W4 正式，零幅另验',host,'原进程未证；严格试验 Torch '+json.loads(line(43,6).split(' ',1)[1])['torch'],'默认精度开关未证；严格仅试验','每动作一图，1行','118只作诊断，正式留原机；V不齐',src)
    begin=dt.fromisoformat(r['log_birth'][:19]);end=dt.fromisoformat(r['exit_mtime'][:19]);sec=(end-begin).total_seconds()
    metric('NDPNet',seed,'实录起止差（共享机、日志代理）',sec/3600,'小时',src)
    metric('NDPNet',seed,'严格重算推算低 / 高',' / '.join(f'{sec/3600*f:.3f}' for f in (246.205/94.244,270.835/78.531)),'占卡小时代理','C46:9-10 C41:'+str(t+2))
    metric('NDPNet',seed,'S0重复 / 跨机四对的峰值',' / '.join(str(float(part(44,i,' max ([^ ]+)'))*1000) for i in [1+t,4+t]),'mm',f'C44:{1+t},{4+t}')
for t,s in enumerate(seeds):
    b=obj(56+t)['types']['all'];hos=part(5,27,r'official (133)')
    v1=' '.join(re.findall(r'(?:python|numpy|torch|cuda|cudnn) [^ ]+',line(49,28)))
    v2=line(50,10).split('/python ')[-1].split('protobuf')[0].strip()
    src=f'C05:27 C47:98-106 C48:98-106 C49:28 C50:10-12 C51:{t+1} C52:{15+7*t}-{21+7*t} C53:8,27,39 C54:231,245 C55:11,22-24 C{56+t}:118-135'
    add('DenseTNT/WOMD',s,'W1-W4 现行',hos,'133现场 '+v1,'坐标输入float32，TF32等未证','1动作 / 行0','主账同源；禁止直接作118噪声基准，原进程版本缺项',src)
    add('DenseTNT/WOMD',s,'0.1m 分子与分母；主账替代候选',part(55,11,'main(118)'), 'N1 '+v2,'输入float32，TF32等未证','1动作 / 行0','与133跨环境，需整体切换裁定；正幅仍须终态',src)
    metric('DenseTNT',s,'跨机同序坐标超1mm / 首选变化',str(b['over_1e3_rows'])+' / '+str(b['other_first_choice_rows']),'动作',src)
    metric('DenseTNT',s,'本机零幅N2逐位相同行',part(52,17+7*t,r': (\d+)'),'动作',src)
write('ENV_CL1278_r2',A);write('METRICS_CL1278_r2',B)
print(len(A)-1,len(B)-1)
