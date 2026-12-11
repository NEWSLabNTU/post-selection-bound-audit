# -*- coding: utf-8 -*-
import json, sys, urllib.parse, time
from probe_access import probe, RAW

for number, title in enumerate(sys.argv[1:]):
    tag='focused_'+''.join(c if c.isalnum() else '_' for c in title)[:100]
    rec, data=probe(tag+'_oa','https://api.openalex.org/works?'+urllib.parse.urlencode({'search':title,'per-page':10}), 'json')
    if data:
        for x in data.get('results',[])[:5]:
            print(json.dumps({k:x.get(k) for k in ['id','title','publication_year','doi','open_access','primary_location','abstract_inverted_index']},ensure_ascii=False),flush=True)
    time.sleep(.5)
