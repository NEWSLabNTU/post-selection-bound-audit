import os,json,urllib.request
from datetime import datetime,timezone
print(datetime.now(timezone.utc).isoformat())
print('metadata only, public endpoint, no scientific content, no inference')
req=urllib.request.Request('https://api.openai.com/v1/models',headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY']})
with urllib.request.urlopen(req,timeout=40) as res:
    data=json.load(res)
    print('HTTP observed',res.status,'expected 200')
names=sorted(item['id'] for item in data['data'] if '6.3' in item['id'] or 'astra' in item['id'].lower())
print('available match',names,'requested GPT-6.3-Astra')