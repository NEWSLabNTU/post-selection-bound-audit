from final28 import *
def admin(n):
 x=authenticated(n).decode()
 links['H'+str(n%100)]=log(n)
 links['X'+str(n%100)]=log(n,'meta.json')
 return x
def aggregate(n):
 text=admin(n)
 line,=[l for l in text.splitlines() if l.startswith('WF_SUMMARY_ONLY ')]
 assert '\nOUTER 0 ' in '\n'+text
 _,closed,recipient,raw=line.split(' ',3)
 assert len(closed)==len(recipient)==64
 a=json.loads(raw)
 ok,delta,ref,mm,mu=a['threshold']
 fmt=lambda x:'缺' if x is None else ('%.6f'%x if type(x)==float else str(x))
 tag=lambda grp:'＋'.join(str(s)[-2:] for s in grp)
 cite='{H%d X%d RECV TR Q13 W}'%(n%100,n%100)
 out=['### 正式结果｜F0-36 '+cite]
 def row(values):
  out.append('| '+' | '.join(map(fmt,values))+' | '+cite+' |')
 def hdr(columns):
  out.extend(['','| '+' | '.join(columns.split())+' | 证据 |','|'+'---|'*(len(columns.split())+1)])
 assert len(a['commit_hwm_kib'])==5
 out.append('\n5,867 件资格中保留九例外，成功窗 5,858。预处理、06、07、08、合并五路提交时峰值依次为 '+'、'.join('%.3f'%(x/2**20) for x in a['commit_hwm_kib'])+' GiB。原生减 CV 的配对带上端严格低于零才过门。'+cite)
 hdr('颗 窗 点值 下端 上端 过门 有标注 无标注 显式空 仅未解析')
 for i,(k,v) in enumerate(sorted(a['gates'].items())):
  assert v['pass']==(int(k) in ok)
  row([k[-2:],v['n'],v['point'],v['low'],v['high'],'是' if v['pass'] else '否',*a['coverage'][i]])
 out.append('\n参照颗 '+str(ref)[-2:]+'，μ＝'+fmt(mu)+'，1% μ＝'+fmt(mm)+'，合并阈值＝'+fmt(delta)+'。缺表示未定义或未通过相应条件。'+cite)
 if ok:
  hdr('颗 量 点值/mm 原带下端 原带上端 原判')
  labels=dict(B_minus_W3='B−W3',N6_S0='B＋W4',S_S0='B＋W1')
  for v in a['core']:
   row([tag(v[3]),labels.get(v[4],v[4]),*v[5:8],v[8] or '—'])
 else:out.append('\n三颗均未过门，八项主表和收益分解全部留缺。'+cite)
 hdr('颗 既选臂 状态 窗 minADE6/mm 首选FDE/mm minFDE6/mm')
 for s,k,st,*nums in a['native']: row([str(s)[-2:] if type(s)==int else '合并',k,st,*nums])
 hdr('颗 空菜单 非空弃权 执行')
 for s,nums in a['support']: row([str(s)[-2:],*(nums or [None]*3)])
 if ok:
  out.append('\n同一支持上的描述量均以 mm 计，净多改善与净少损失之和为 W2。保留负值。R 是逐窗事后二选一参照，不作部署效果或检验。'+cite)
  hdr('颗 W2 净多改善 净少损失 h_S h_N p q 改善反向代价 避损反向代价 R')
  for c,d in zip(a['W2_side_mm'],a['gain_appendix_mm'],strict=True):
   assert c[:3]==d[:3]
   if c[4]!=None:assert abs(c[3]-c[4]-c[5])<1e-7
   row([tag(c[1]),*c[3:],*d[3:]])
 out.append('\n五路及外层退出核符，接收摘要 '+recipient+'，关闭摘要 '+closed+'。逐窗、键及私表留在原域。'+cite)
 return '\n'.join(out)
