from pathlib import Path
import json,datetime,csv,hashlib,shutil
o=Path(__file__).resolve().parent
records=o/'records'
def read(t):return list(csv.DictReader((o/t).open(),delimiter='\t'))
arrival=read('ARRIVAL.tsv')
export=read('EXPORT.tsv')
chunks=read('TRANSPORT.tsv')
raw=sum(int(x['bytes']) for x in arrival)
print('each binary',int(export[0]['bytes']),'binary total',sum(int(x['bytes']) for x in export),'raw with manifests',raw)
for leg in ['down','up']:
    sec=sum(float(x[leg+'_seconds']) for x in arrival)
    print(leg,'logical bytes per second nearest integer',round(raw/sec),'sum successful call seconds',sec)
print('export total elapsed by source seconds',sum(int(x['export_s']) for x in export))
print('retained PC manifests',len(list((o/'relay_pc').glob('*.manifest.json.0.wire'))))
print('bulk relay frames under PC relay expected 0 observed',len(list((o/'relay_pc').glob('*.bin.*.wire'))))
start=0
remaining=[]
for seed in ['06','07','08']:
    j=json.loads((records/('cleanup_'+seed+'_a.json')).read_bytes())
    for x in j['items']:
        p=Path(x['path'])
        if p.exists():
            assert p.stat().st_size==x['size'] and hashlib.sha256(p.read_bytes()).hexdigest()==x['sha']
            remaining.append((x['size'],x['path']))
        elif x['kind']!='wire':start+=x['size']
print('logical bytes removed excluding hardlink duplication',start,'remaining',remaining)
print('remote frame and control script manifests')
for p in sorted(o.iterdir()):
    if p.suffix in ('.py','.sh','.ps1') or p.name.startswith('PLAN'):print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('controller retries',sum(1 for f in records.glob('pc_*.txt') for line in f.read_text().splitlines() if 'WRAPPER_SLOT_COLLISION' in line))
print('now',datetime.datetime.now().astimezone().isoformat(),'D available',shutil.disk_usage(o).free,'C available',shutil.disk_usage('C:/').free)
