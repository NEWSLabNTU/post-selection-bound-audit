"""Derive only supported latency measures from saved records; no new launch."""
from pathlib import Path
import datetime,hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def read(p):
    data=p.read_bytes();return dict(path=str(p),sha256=hashlib.sha256(data).hexdigest(),value=json.loads(data))
def epoch(s):return datetime.datetime.fromisoformat(s).timestamp()
save('p13_parser.before.json',dict(script_sha256=sha(Path(__file__)),at=time.time()))
remote=json.loads((R/'p13_raw.stdout.txt').read_bytes())
roots=[B/'amendment04_work/rehearsal241_01/site/cl286_noise_controls_execution',Path(r'D:\Codex\r241\cl286_noise_controls_execution'),Path(r'D:\Codex\r242\cl286_noise_controls_execution')]
local=[]
for root in roots:
    runs=root/'preflight_runs'
    if not runs.is_dir():continue
    for run in sorted(runs.iterdir()):
        if not run.is_dir():continue
        folders=[run]
        if (run/'controller_sessions').is_dir():folders+=sorted(p for p in (run/'controller_sessions').iterdir() if p.is_dir())
        for folder in folders:
            if not (folder/'controller_session.json').is_file():continue
            session=read(folder/'controller_session.json')
            if session['value'].get('action') not in ('launch','continue'):continue
            entry=dict(session=session,launch=None,launch_call_exit=None,first_poll_with_launch=None)
            if (folder/'remote_launch.json').is_file():entry['launch']=read(folder/'remote_launch.json')
            nonce=None if entry['launch'] is None else entry['launch']['value']['request']
            connections=folder/'connections'
            if connections.is_dir():
                for conn in sorted(connections.iterdir()):
                    if not conn.is_dir():continue
                    if conn.name.endswith('_launch') and (conn/'launch.exit.json').is_file():entry['launch_call_exit']=read(conn/'launch.exit.json')
                    if conn.name.endswith('_poll') and nonce and (conn/'poll.stdout.txt').is_file() and (conn/'poll.exit.json').is_file():
                        values=[json.loads(l[len('CL286_RPC '):]) for l in (conn/'poll.stdout.txt').read_text(encoding='utf-8').splitlines() if l.startswith('CL286_RPC ')]
                        if len(values)==1 and (values[0].get('launch') or {}).get('request')==nonce:
                            entry['first_poll_with_launch']=dict(stdout_path=str(conn/'poll.stdout.txt'),stdout_sha256=sha(conn/'poll.stdout.txt'),exit=read(conn/'poll.exit.json'));break
            local.append(entry)
save('P13_LOCAL_RECORDS.json',local)
launches=[]
for group in remote['roots']:
    for run in group['runs']:
        requests={r['value']['request']['request']:r for r in run['records'] if '/launch_requests/' in r['path']}
        for rec in [r for r in run['records'] if '/launches/' in r['path']]:
            launch=rec['value'];nonce=launch.get('request');request=requests.get(nonce)
            found=[r for r in local if r['launch'] is not None and r['launch']['value'].get('request')==nonce]
            row=dict(run=run['path'],generation=launch['generation'],request=nonce,launch_record=rec,launch_request=request,exact_desktop_send_to_publication_seconds=None,historical_load=None,historical_load_scope='not recorded in selected launch/request/controller records')
            row['server_request_at_to_started_seconds']=None if request is None else epoch(launch['started'])-epoch(request['value']['at'])
            row['server_proxy_precision']='timestamps have whole-second precision; not desktop send and not file publication timestamp'
            row['desktop_observation_bounds']=[]
            for item in found:
                if item['first_poll_with_launch'] is not None:
                    seconds=epoch(item['first_poll_with_launch']['exit']['value']['at'])-epoch(item['session']['value']['at'])
                    row['desktop_observation_bounds'].append(dict(controller_session_to_first_observation_seconds=seconds,conservative_upper_bound_seconds=seconds+1,meaning='same desktop clock; session record precedes send; successful poll completion follows launch publication; +1 second rounding',session_path=item['session']['path'],first_observation_path=item['first_poll_with_launch']['exit']['path']))
            launches.append(row)
result=dict(current_load=dict(at=remote['at'],load_average=remote['load_average'],proc_loadavg=remote['proc_loadavg']),launches=launches,remote_roots=len(remote['roots']),launch_count=len(launches),local_sessions=len(local),source_raw_sha256=sha(R/'p13_raw.stdout.txt'),no_launch_performed=True,exact_original_send_timestamp_available=False)
save('P13_RESULT.json',result);save('p13_parser.after.json',dict(script_sha256=sha(Path(__file__)),at=time.time()))
print(json.dumps(dict(launches=len(launches),local_sessions=len(local),server_proxies=[r['server_request_at_to_started_seconds'] for r in launches],desktop_upper_bounds=[b['conservative_upper_bound_seconds'] for r in launches for b in r['desktop_observation_bounds']],current_load=result['current_load']),ensure_ascii=False))
