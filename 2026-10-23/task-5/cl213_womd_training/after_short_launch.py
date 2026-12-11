import pathlib,json,time,subprocess,os
b=pathlib.Path('/home/thsxw/womd_training/cl213')
while not (b/'short_pipeline_terminal.json').exists():time.sleep(5)
s=json.loads((b/'short_pipeline_terminal.json').read_text());assert s['status']=='PASS',s
os.execv('/usr/bin/python3',['python3','-B',str(b/'formal_scheduler.py')])
