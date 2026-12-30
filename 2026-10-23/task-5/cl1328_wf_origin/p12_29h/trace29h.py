"""Static source excerpts for the independent axis upstream of physical.census.
No original module is run, imported, or queried for members.
"""
import base64,io,json,re,hashlib,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
root=D.parents[1]
def compare(key,want,got):
    print(key,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def run():
    cold=(root/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
    compare('software only','7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2',hashlib.sha256(cold).hexdigest())
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        tree=z.read('wf24/WF21_tree.zip')
    with zipfile.ZipFile(io.BytesIO(tree)) as z:
        for k in ('inputs','native_link','native_exception','site_calls','origin','operator_main','native_provider','cursor','bound'):
            name='wf16/'+k+'.py'
            b=z.read(name)
            compare(k+' mapping',True,hashlib.sha256(b).hexdigest()==code[name])
            for i,line in enumerate(b.decode().splitlines(),1):
                if not re.search(r'\bidentity\b|metadata|sdc_id|superset|scenario_id|source_sdc|roster_pin|prelabel|original_rows|source_ids|exception|stages?\b|traces|stage_rows|census\(|def .*?(?:bound|projection|manifest|identity|payload)|cache_ids|stage_file|approval|original_protocol|identity_rows',line,re.I): continue
                if len(line)>250 or re.search(r'[a-fA-F0-9]{20}|/home|/mnt|/(?:tmp|data)|credential|password|private key|[a-z0-9+/]{75}',line,re.I):continue
                print(k,i,line,file=o)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/trace.txt').open('x',encoding='utf-8',newline='\n') as o:run()
