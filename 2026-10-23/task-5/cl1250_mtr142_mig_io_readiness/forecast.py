"""CL1250. Local timing metadata only. Scenario arithmetic, no training or result data."""
import json,statistics as st,math
from datetime import datetime,timedelta,timezone
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'cl471_wayformer_training'/'remote'/'ssh142_log'
tz=timezone(timedelta(hours=8))
history=(base/'3033_10.2.15.142/stdout.txt').read_text(encoding='utf-8-sig').splitlines()
epochs={}
for line in history:
    if line.startswith('EPOCH '):
        _,n,e,count,start,end,t0,t1,s,ok=line.split()
        assert ok=='True' and int(start)==0 and int(count)==int(end)+1
        epochs[int(n),int(e)]=(int(count),float(t0),float(t1))
for n in [6,7,8]:
    print(next(x for x in history if x.startswith('SPAN ') and ('2026100%d'%n) in x))
def per(n,e):
    q,a,b=epochs[n,e]
    return (b-a)/(q-1)
B=epochs[6,1][0]
assert B==epochs[8,1][0]==11029 and all(epochs[6,k][0]==B for k in range(1,41))
handoff=st.mean(epochs[6,k+1][1]-epochs[6,k][2] for k in range(1,40))
warm=st.mean(per(6,k) for k in range(2,41))
cur=per(7,1)
prior=per(8,1)
print('Batches_per_epoch',B,'gap_s',handoff,'06_epochs2to40_s',warm,'07_running_s',cur,'08_epoch1_s',prior)
logs=(base/'3035_10.2.15.142/stdout.txt').read_text(encoding='utf-8-sig').splitlines()
parts={}
for line in logs:
    if line.startswith('{"tag"'):
        v=json.loads(line)
        assert v['tag'] not in parts
        parts[v['tag']]=v
for k in ['before','creation','loaded','after']:
    v=parts[k]
    step=v['end']['row'][1]-v['start']['row'][1]
    dt=v['end']['t']-v['start']['t']
    assert v['start']['row'][0]==v['end']['row'][0]==1
    assert step==v['batches'] and dt==v['seconds'] and step>0
    print(k,'idx',v['start']['row'][1],v['end']['row'][1], 'count',step,'s',round(dt,3),'batch_s',round(dt/step,5),'disk_busy_pct',round(v['busy_pct'],2),'drive_MiBs',round(v['disk_read_MiBs'],4),'probe_MiBs',round(v['probe_read_MiBs'],4),'probe_IOPS',round(v['added_reads']/dt,2))
def rate(*names):
    return sum(parts[k]['batches'] for k in names)/sum(parts[k]['seconds'] for k in names)
R=rate('before','after')
L=rate('loaded')
F=R/L
print('Pooled_base_rate',R,'loaded_rate',L,'throughput_change_pct',100*(L/R-1),'duration_change_pct',100*(F-1))
print('Throughput change vs before and after %',*[100*(L/rate(k)-1) for k in ('before','after')])
print('Probe pressure_s',parts['preserved']['pressure_seconds'])
p=parts['after']
now=datetime.fromisoformat(p['time']).astimezone(tz)
left=B-1-p['end']['row'][1]
print('Current end observation',now,'batches to epoch 1 end',left)
print('07 epoch 1 last batch ETA at running mean',now+timedelta(seconds=left*cur))
resume=datetime(2026,12,15,12,30,tzinfo=tz)
print('Scenario origin = 08 first resumed batch, no authorization:',resume)
def show(t):
    return (resume+timedelta(seconds=t)).strftime('%m-%d/%H:%M')
def scenario(name,v7,v8,f7,f8):
    # 07 continues from last observation. 08 has 39 full epochs left.
    # 06 mean gap between epochs includes the first step of the following epoch.
    # Fixed gap assumption during overlap. No extra gap before the first resumed batch.
    a0=cur*left+39*((B-1)*v7+handoff)-(resume-now).total_seconds()
    b0=39*(B-1)*v8+38*handoff
    assert a0>0
    a=a0-39*handoff
    b=b0-38*handoff
    t7=a*f7+39*handoff
    t8=b*f8+38*handoff
    joint=min(t7,t8)
    e7=joint+max(0,1-joint/t7)*a0
    e8=joint+max(0,1-joint/t8)*b0
    print(name,'factor7,8',round(f7,4),round(f8,4),'07',show(e7),'08',show(e8),'delay07_h',round((e7-a0)/3600,2),'serial_last',show(a0+b0),'saved_h',round((a0+b0-max(e7,e8))/3600,2))
for name,r in [('warm06',warm),('current07',cur)]:
    for desc,f in [('no penalty',1),('measured ratio',F),('before ratio',rate('before')/L),('after ratio',rate('after')/L),('twice',2)]:
        scenario(name+' '+desc,r,r,f,f)
# Historical slow 08 rate already includes competition. Do not apply a second full penalty to it.
scenario('07 measured ratio, 08 prior contended pace',cur,cur,F,prior/cur)
