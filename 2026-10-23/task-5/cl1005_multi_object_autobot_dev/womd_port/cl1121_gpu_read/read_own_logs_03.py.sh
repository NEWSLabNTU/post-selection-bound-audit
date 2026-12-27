date -Iseconds
B=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
/usr/bin/python3 -I -S -B - <<'PY'
import json, datetime as D
B='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/'
wall={}
for s,w,r in (('06','waiter_s06_later','RELEASE_P7_S06_LATER'),('07','waiter_s07_later','RELEASE_P7_S07_LATER')):
    seg=json.load(open(B+'RELEASE/%s.json'%r))['segments']
    ev=[json.loads(x) for x in open(B+w+'/events.jsonl')]
    end={e['n']:e for e in ev if e['kind']=='segment_end'}; st={e['n']:e for e in ev if e['kind']=='segment_start'}
    for n,g in enumerate(seg):
        key=(g['segment'],g.get('method'),g.get('amplitude_index'))
        ws=end.get(n,{}).get('wall_seconds'); wall[(s,)+key]=ws
        print('seed',s,'n',n,*key,'start',st.get(n,{}).get('time'),'end',end.get(n,{}).get('time'),'rc',end.get(n,{}).get('rc'),'wall_seconds',ws)
PY
echo "== sizes of our sets"; nice -n 19 du -sBM $B/sets/* | sort -k2
df -BG /mnt/evo | tail -1
echo "=== end"
