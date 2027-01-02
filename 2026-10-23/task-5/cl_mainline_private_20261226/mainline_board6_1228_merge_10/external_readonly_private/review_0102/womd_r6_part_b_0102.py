"""SUPP07 B, WOMD readers. Use only first-read scores and saved, label-free prediction paths."""
from pathlib import Path
import inspect, sys, runpy, subprocess, hashlib, json, base64
home=Path(__file__).resolve().parent
A=runpy.run_path(str(home/'table_a_paired_0102.py'))
ND=A['ND']; AB=A['AB']
r6=(home/'out_in_split_r6.py').read_bytes()
def adapter(model):
    if model=='NDPNet':
        text=A['ndcode']()
        manifest=json.loads(Path('cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/ledger_refs.json').read_bytes())
        intro="""import math
from array import array
ROW=np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)],align=False)
pred=Path('/REDACTED/local_v2_f0b1cd25c02972b20c5bdebe')
ss=[]
refs="""+repr({k:(v['manifest'],v['manifest_sha']) for k,v in manifest.items()})+"""
"""
        text=text.replace('for j,seed in enumerate(seeds):',intro+'''for j,seed in enumerate(seeds):
    nm,pin=refs[seed]
    raw=(pred/nm).read_bytes()
    check(hashlib.sha256(raw).hexdigest()==pin,'manifest')
    mh=json.loads(raw)
    wh={w['window_id']:w for w in mh['windows']}
    requests=[]''')
        text=text.replace('            pick.append(-1 if choice is None else keys.index(choice))','''            pick.append(-1 if choice is None else keys.index(choice))
            if choice is not None and keys:
                wx=wh[a['id']]
                check(len(act)==wx['rows'] and len(keys)==n*L,'action span')
                check(all(k==['R',ix//L+1,ix%L] for ix,k in enumerate(keys)),'slot-ordinal')
                requests.append((wx['first'],n,r[-2],r[-1],wx['rows'],wx['stream_sha256']))''')
        text=text.replace('    bb.append(base);','''    step=np.full(len(scores),np.nan)
    with (pred/mh['file']).open('rb') as pf:
        for start,n,left,right,total,pin0 in sorted(requests):
            pf.seek(start*ROW.itemsize)
            raw=pf.read(total*ROW.itemsize)
            check(hashlib.sha256(raw).hexdigest()==pin0,'stream')
            rows=np.frombuffer(raw,ROW)
            idx=np.r_[0,np.arange(1+n,1+n+right-left)]
            xy=rows['xy'][idx,rows['top'][idx],:30,:2]
            step[left:right]=np.linalg.norm(xy[1:]-xy[:1],axis=2).mean(1)*1000
    ss.append(step)
    bb.append(base);''')
        text+="\nz['step']=np.stack(ss)\n"
        return text
    head=A['payload']('AutoBot').split('def table_a(')[0]
    conf=json.loads(Path('cl436_womd_reader_implementation/s12/records/second_use_r5_interface/p12_ab_31f_20270101/evo20_r5/config.json').read_bytes())
    config={k:(v['dir'],v['index_sha256']) for k,v in conf['ledgers'].items()}
    head=head.replace('def scoring_inputs(samples):','preds='+repr(config)+'\nallstep=[]\ndef scoring_inputs(samples):')
    head=head.replace('        seen_rank = 0','''        seen_rank = 0
        ledger,indexpin=preds[str(seeds[j])]
        ixraw=(Path(ledger)/'INDEX.json').read_bytes()
        if hashlib.sha256(ixraw).hexdigest()!=indexpin:raise ValueError('ledger index')
        ix={v['scenario_id']:v for v in json.loads(ixraw)}
        step=array('d')''')
    head=head.replace('                subindex.append(-1 if pick[i] == -1 else mapped[pick[i]])','''                subindex.append(-1 if pick[i] == -1 else mapped[pick[i]])
                if pick[i]==-1 or not replacement:
                    step.extend([np.nan]*len(replacement))
                else:
                    lr=ix[w]
                    raw=(Path(ledger)/lr['file']).read_bytes()
                    if hashlib.sha256(raw).hexdigest()!=lr['sha256']:raise ValueError('ledger shard')
                    with np.load(io.BytesIO(raw),allow_pickle=False) as pred:
                        idx=np.flatnonzero(pred['a_type']==2)
                        ax=[(int(rr[0]),int(rr[1]),int(rows[rr[0]]['i_index'])) for rr in replacement]
                        if ax!=list(zip(idx,pred['o_slot'][idx],pred['i_index'][idx])):raise ValueError('action order')
                        kk=np.r_[0,idx]
                        xy=pred['traj'][kk,pred['top1'][kk].astype(int),:30,:2].astype(np.float64)
                        step.extend(np.linalg.norm(xy[1:]-xy[:1],axis=2).mean(1)*1000)''')
    head=head.replace('        scores.append(np.asarray(errors','        allstep.append(np.asarray(step))\n        scores.append(np.asarray(errors')
    return head+"\nN=len(items[0][1]); own=np.diff(z['r_ptr'])>0; z['step']=np.stack(allstep)\n"
def run_B(R,z,keep,own,D,M,model):
    import numpy as np, math
    cls=R.hits(z,'native')[0]; v=R.detail(z,'native')
    peaks=R.largest(v,'gain_over_step')
    R.need(peaks<=R.TOL_MM,'gain-step')
    lines=[]; put=lines.append
    names=['06','07','08','合并']
    def fmt(x):
        return '%.6f'%x if np.isfinite(x) else '—'
    def row(name,vals):
        put('| '+name+' | '+' | '.join(map(str,vals))+' |')
    def header(t,heads=names):
        put('\n### '+t+'\n')
        row('项目',heads); row('---',['---:']*len(heads))
    def cells(k,a):
        t=list(a.sum(axis=0));row(k,t+[int(a[:,keep].sum())])
    def mean(k,x,a,share=False):
        obs=[x[:,i][a[:,i]] for i in range(3)]
        panel=[np.mean(w) if len(w) else np.nan for w in obs]
        pool=x[:,keep][a[:,keep]]
        row(k,[fmt(w) for w in panel]+[fmt(pool.mean() if len(pool) else np.nan)])
    def med(k,x,a):
        pools=[x[:,i][a[:,i]] for i in range(3)]+[x[:,keep][a[:,keep]]]
        row(k,[fmt(np.median(z)) if len(z) else '—' for z in pools])
    def tab(entries,with_band):
        chunks=[]
        for key,x,sel in entries:
            a=np.where(sel,x,0.)
            q=np.column_stack((a,a[:,keep].mean(axis=1)))
            q[~own]=np.nan
            chunks.append(q)
        V=np.column_stack(chunks)
        point=np.nanmean(V,axis=0)
        draws=D.draw_means(M,V) if with_band else None
        for j,(key,x,sel) in enumerate(entries):
            ans=[]
            for i in range(4*j,4*j+4):
                vv=fmt(point[i])
                if with_band:
                    band=D.strict_band(draws[:,i])
                    if band is not None:vv+=' [%.6f, %.6f]'%(math.floor(band[0]*1e6)/1e6,math.ceil(band[1]*1e6)/1e6)
                    else:vv+=' [未定义]'
                ans.append(vv)
            row(key,ans)
    put('# '+model+' WOMD · 补充 07 乙部')
    put('\n事后描述。相对原生不动的 Top-1，30 帧平均位移长度和收益单位均为 mm。只用已有评分及无标签预测。')
    put('贡献按原可替换窗分母，类外补零，合并先对同场景过闸颗等权。与甲部同一场景抽号，共 %d 抽，A95 端点向外显示。计数、步长比、可匹配率和类内均值的合并按过闸颗窗次汇集。'%len(M))
    put('可换场景 %d。r6 只在 S 出手窗计算步长。'%own.sum())
    put('\n## 乙 1 · 选中动作的相对步长')
    for name,kind,mask in [(s,'class',cls==i+1) for i,s in enumerate(('同一对','只槽位同','只候选同','都不同'))]+[('整对未中','pair',np.isin(cls,R.GROUPS['pair'])),('槽位未中','slot',np.isin(cls,R.GROUPS['slot']))]:
        header(name);ratio=v[kind+'|step_ratio']; ok=mask & np.isfinite(ratio)
        cells('窗次',mask);cells('同类只有一个格子',mask&(v[kind+'|cells']==1));cells('同类均步长为零',mask&~ok)
        mean('步长比均值',ratio,ok);med('步长比中位数',ratio,ok);mean('步长达到同类最大值的比例（含并列）',v[kind+'|step_is_largest'],mask)
    put('\n## 乙 2 · 同步长与双侧插值')
    put('\n优先取步长完全相同的其他动作，否则在给定倍率内按两侧平均步长插值。每个格子都排除自己。M 为该窗同类平均，d 为选中动作减参照，b 为轮换所有可匹配动作得到的 d 的均值。g−M = (d−b) + b + (参照−M)。')
    for name,k,mask in [('都不同','class',cls==4),('槽位未中','slot',np.isin(cls,R.GROUPS['slot']))]:
        x=v['g']-v[k+'|M']
        for f in R.FACTORS:
            h=k+'|%g|'%f
            get=lambda a:v.get(h+a,np.full(cls.shape,np.nan))
            rule=get('rule'); ok=mask&(rule>0); no=mask&(rule==0)
            title=name+' · %.2f 倍'%f
            header(title+' · 窗次')
            cells('可匹配',ok); cells('同步长',mask&(rule==1));cells('双侧',mask&(rule==2));cells('不可匹配',no);cells('只有一个可匹配格子',ok&(get('matchable_cells')==1)); mean('匹配比例',(rule>0).astype(float),mask)
            entries=[('可匹配 g−M',x,ok),('d',get('d'),ok),('b',get('b'),ok),('d−b',get('d-b'),ok),('参照−M',get('ref-M'),ok),('不可匹配 g−M',x,no)]
            header(title+' · 贡献');tab(entries,f==R.FACTORS[0])
            header(title+' · 各自类内均值，按窗次等权')
            for key,xx,sel in entries:mean(key,xx,sel)
    put('\n匹配后剩余差额只与所用参照比较。方向、逐帧步长和曲率都可能不同。无法匹配的部分保留。')
    put('分析使用 out_in_split_r6.py，原脚本 SHA-256 为 '+H6+'。')
    print('\n'.join(lines))
def request(model):
    enc=base64.b64encode(r6).decode()
    raw=adapter(model)
    return raw+f"\nimport base64,types\nR=types.ModuleType('out_in_split_r6')\nH6={hashlib.sha256(r6).hexdigest()!r}\nexec(base64.b64decode({enc!r}),vars(R))\n"+inspect.getsource(run_B)+f"\nrun_B(R,z,keep,own,D,M,{model!r})\nPY\n"
if __name__=='__main__':
    model=sys.argv[1]
    f=(ND if model=='NDPNet' else AB)/(model+'_B_r6.withheld-request')
    f.write_bytes(request(model).encode('utf8'))
    print(f)
