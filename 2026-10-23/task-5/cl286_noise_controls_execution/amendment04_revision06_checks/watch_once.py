import base64,json,time
from pathlib import Path
from remote import C,execute
stamp=time.strftime('%Y%m%dT%H%M%S')
observed=json.loads(execute('observe_'+stamp,(C/'observe_remote.py').read_text(encoding='utf-8')))
out={}
for key,run in observed['runs'].items():
    def doc(name):
        record=run['files'].get(name)
        return json.loads(base64.b64decode(record['body_base64'])) if record else None
    out[key]={'heartbeat':doc('heartbeat.json'),'terminal':doc('terminal.json'),
              'steps':{k:{n:v for n,v in doc(k+'.json').items() if n!='evidence' and n!='identity'} for k in 'abcdefghij' if k+'.json' in run['files']},
              'ownership':{k:v for k,v in run['ownership'].items() if k in ('same_process','group_present','starter_present','nice','io_priority','io_counters')},
              'run_log_tail':run.get('run_log_tail','')[-1500:]}
print(json.dumps(out,ensure_ascii=True))
