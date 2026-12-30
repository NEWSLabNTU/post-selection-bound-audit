"""P12. Local consume of the two pending wrapper receipts only. No remote commands."""
from pathlib import Path
import sys, time, math, hashlib, json
from datetime import datetime,timezone,timedelta
ROOT=Path(__file__).resolve().parent
expected=[
  {
    "tag": "AB29K01",
    "model": "AutoBot",
    "n": 12781,
    "start": 1798513749380972203,
    "bind": "d52d2ae0e2594cd6225a851011697b6eb69f058a1b4b4bba1ab72fa0bf48c6ab",
    "file": "cl131_post_seed2_tools/phase_b/ssh_log/12781_10.4.42.241/request.txt",
    "request": "a329c516b92c5d6df0b71dc0d8df7aadc8b9985edf0a1b53028319fe0a5b717b",
    "raw": "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
  },
  {
    "tag": "WF29K01",
    "model": "Wayformer",
    "n": 12787,
    "start": 1798514138710320286,
    "bind": "a4aa961c0668499ed633c94dfe44f7209ddd59a7a2b9874d82bdf02c6eb2959c",
    "file": "cl131_post_seed2_tools/phase_b/ssh_log/12787_10.4.42.241/request.txt",
    "request": "548e186785a7f6a86a74dd5780241889c4e2bd324419ea54b6ad0e7e3f28c4c2",
    "raw": "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
  }
]
labels=['total','read','project-and-draw']+[w+'/'+s for w in ['AB','none','A','B'] for s in ['generate','fit-combine','fixed','profile']]
def need(b,why):
    if not b:raise ValueError(why)
def sha(data):return hashlib.sha256(data).hexdigest()
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'keys')
    return d
def parse(raw):return json.loads(raw,object_pairs_hook=unique)
def nonneg(n):return type(n) is int and n>=0
def validate(d,p):
    need([d['attempt'],d['bind'],d['start_ns']]==[p['tag'],p['bind'],p['start']],'identity')
    need(d['state']=='COMPLETE' and nonneg(d['rc']) and d['rc']==0,'remote')
    need(all(nonneg(d[k]) and d[k]>0 for k in ('elapsed_ns','start_ns','end_ns','max_child_rss_bytes')) and d['start_ns']<d['end_ns'],'clock')
    c=d['report']
    need(c['terminal']=='ok' and nonneg(c['worker_exit']) and c['worker_exit']==0,'worker')
    need(nonneg(c['sample_misses']) and c['sample_misses']==0 and c['unmeasured']==c['failed_stages']==[],'measurement')
    rows=c['stages']
    need(sorted(rows)==sorted(labels),'stages')
    for row in rows.values():
        need(row['status']=='ok' and nonneg(row['misses']) and row['misses']==0,'stage')
        x=row['seconds']
        need(type(x) in (float,int) and math.isfinite(x) and x>=0,'seconds')
        need(nonneg(row['tree_peak_rss_bytes']) and row['tree_peak_rss_bytes']>0,'peak')
    t=rows['total']
    need(0<t['seconds']<=d['elapsed_ns']/1.e9 and t['tree_peak_rss_bytes']==max(x['tree_peak_rss_bytes'] for x in rows.values()),'bounds')
    if p['tag']=='WF29K01':
        log=d['journal']
        need(log['last']==['returned','worker'] and not d.get('journal_invalid'),'closed')
        need([log['events_per_role'][k] for k in ('history','trajectory','read','consume')]==[11716,35148,1,1],'roles')
    return t
def request(p):
    raw=Path(p['file']).read_bytes()
    need(sha(raw)==p['request'] and sha(raw.replace(b'\r\n',b'\n'))==p['raw'],'request')
def ingest(p,root):
    raw=(root/'meta.json').read_bytes()
    m=parse(raw)
    need([m['n'],m['host'],m['request_sha256']]==[p['n'],'10.4.42.241',p['raw']],'metadata')
    need(nonneg(m['rc']) and m['rc']==0,'ssh')
    out=(root/'stdout.txt').read_bytes()
    err=(root/'stderr.txt').read_bytes()
    need(not err and m['stderr_sha256']==sha(err) and m['stdout_sha256']==sha(out),'streams')
    d=parse(out)
    t=validate(d,p)
    end=datetime.fromtimestamp(d['end_ns']/1e9,timezone(timedelta(hours=8))).isoformat()
    def dur(s):return '%d h %02d min %.3f s (%0.6f s)'%(s//3600,(s%3600)//60,s%60,s)
    def mem(b):return '%.4f GiB (%d bytes)'%(b/2**30,b)
    return '\n'.join([p['model']+' · '+p['tag']+' · 241 #'+str(p['n']),
        'P12 无标签演练，计时回执通过。原域准入复核与正式读取另列。','结束  '+end,
        '读入至归约  '+dur(t['seconds']),'工作进程树采样峰值  '+mem(t['tree_peak_rss_bytes']),
        '含启动总用时  '+dur(d['elapsed_ns']/1e9),'单进程系统高水位  '+mem(d['max_child_rss_bytes']),
        '19/19 测量项完整，漏采 0，启动口、外层、工作进程退出均为 0。',''])
def main(pin):
    own=Path(__file__)
    need(sha(own.read_bytes())==pin,'tool')
    dest=ROOT/'P12_29K_time'
    paths=[Path(p['file']).parent for p in expected]
    for p in expected:request(p)
    limit=time.monotonic()+48*3600
    dest.mkdir(exist_ok=False)
    with (dest/'README.txt').open('x',encoding='utf-8-sig') as f:
        f.write('P12 · 241 · 本次计时回执\n\nAutoBot 与 Wayformer 各有一份独立文本。已收的先出，未生成的尚无核定终值。\n仅凭本机两个原启动口关闭后的完整回执出具。若核对失败，只记未核准。采样峰值不等于系统高水位。\n')
    pending={0,1}
    print('WAITING',flush=True)
    while pending:
        for i in sorted(pending):
            p=expected[i]
            if time.monotonic()>=limit:
                print('PC_LIMIT',p['model'],flush=True)
                return 2
            if not (paths[i]/'meta.json').is_file():continue
            # Completed wrappers write metadata last. Never issue a remote request.
            time.sleep(1)
            try:
                request(p)
                report=ingest(p,paths[i])
                need(sha(own.read_bytes())==pin,'tool')
            except Exception as ex:
                report=p['model']+' · 本机未核准完整计时。须核原退出和原始行政回执，不能推断整格通过。\n'
                print('CHECK_REQUIRED',p['tag'],type(ex).__name__,flush=True)
            with (dest/(p['model']+'.txt')).open('x',encoding='utf-8-sig') as out:out.write(report)
            print(p['tag'],report,flush=True)
            pending.remove(i)
        if pending:time.sleep(5)
    return 0
if __name__=='__main__':raise SystemExit(main(sys.argv[1]))
