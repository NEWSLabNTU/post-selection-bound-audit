from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "1010": [
  "cl_mainline_coord_resume_20261226\\takeover\\DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "1011": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "1016": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\records\\basis_e.txt",
  "f3073a2d9f7b081aa67b0c959f5f296736ae48569030bfb8839b54fc3d894e68"
 ],
 "4811": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\build_contact7.py",
  "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
 ],
 "8300": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\HANDOFF_ID7.md",
  "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
 ],
 "8301": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\CLAIMS_HANDOFF_ID7.txt",
  "989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"
 ]
}
import base64, csv, datetime, io, json, urllib.request, urllib.parse, urllib.error, zipfile
from email.parser import BytesHeaderParser
from pathlib import PurePosixPath
VERSION='3.16.0'
TAG='cp310-cp310-manylinux_2_28_x86_64'
INFO='h5py-'+VERSION+'.dist-info/'
INDEX='https://pypi.org/pypi/h5py/'+VERSION+'/json'
def now():return datetime.datetime.now().astimezone().isoformat()
def save(name,data):
    with (D/name).open('xb') as f:f.write(data)
    ck('local '+name,sha((D/name).read_bytes()),sha(data))
def dump(obj):return (json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def urlok(url,host):
    u=urllib.parse.urlsplit(url)
    require(u.scheme=='https' and u.netloc==host and not u.fragment and not u.query,'origin')
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        raise ValueError('redirect')
def fetch(url,host,file):
    urlok(url,host)
    print('HTTPS GET',now(),url,flush=True)
    op=urllib.request.build_opener(NoRedirect)
    req=urllib.request.Request(url,headers={'User-Agent':'Python-urllib/3.9','Accept-Encoding':'identity'},method='GET')
    try:
        with op.open(req,timeout=90) as p:
            ck('status',p.status,200)
            ck('URL',p.geturl(),url)
            print('HTTP metadata',p.headers.get('Date'),p.headers.get('Content-Length'),p.headers.get('Content-Type'),flush=True)
            data=p.read()
    except urllib.error.HTTPError as e:
        save('records/first_http.bin',e.read())
        raise
    save(file,data)
    print('downloaded',now(),file,len(data),sha(data),flush=True)
    return data
def target(name):
    return bool(re.fullmatch(r'h5py-3\.16\.0-cp310-cp310-(?:[\w.]+\.)?manylinux_2_28_x86_64(?:\.[\w.]+)?\.whl',name))
def checked(raw,ref):
    require(sha(raw)==ref,'publication hash')
def record_hash(buf):
    return 'sha256='+base64.urlsafe_b64encode(hashlib.sha256(buf).digest()).decode().rstrip('=')
def record_check(buf,h,size):
    require((record_hash(buf),str(len(buf)))==(h,size),'RECORD')
def reject(name,fn,args,reason):
    try:fn(*args)
    except ValueError as ex:ck('NEG '+name,str(ex),reason)
    else:ck('NEG '+name,'accepted',reason)
def verify_plan():
    doc=(D/'PLAN_WHEEL_E.md').read_bytes()
    rec=(D/'CLAIMS_PLAN_WHEEL_E.txt').read_bytes()
    ck('plan',sha(doc),sys.argv[2])
    ck('gate',sha(rec),sys.argv[3])
    lines=rec.decode('utf-8-sig').splitlines()
    ck('last',lines[-1],'RESULT: PASS')
    ck('bound','draft sha256 after fill: '+sha(doc) in lines,True)
def main():
    self_pin()
    verify_plan()
    ticket(1010,1011)
    ticket(8300,8301)
    pin(1016);pin(4811)
    demo='h5py-'+VERSION+'-'+TAG+'.whl'
    ck('POS target',target(demo),True)
    ck('NEG arch',target(demo.replace('x86_64','aarch64')),False)
    reject('origin',urlok,('https://other.invalid/example.whl','files.pythonhosted.org'),'origin')
    reject('digest',checked,(b'ab',sha(b'a')),'publication hash')
    reject('record',record_check,(b'ab',record_hash(b'ab'),'1'),'RECORD')
    for name in ['records/release.json','official.whl','records/members.tsv','REFERENCE_E.json']:
        ck('new '+name,(D/name).exists(),False)
    data=fetch(INDEX,'pypi.org','records/release.json')
    page=json.loads(data)
    ck('PyPI project',[page['info']['name'],page['info']['version']],['h5py',VERSION])
    rows=[p for p in page['urls'] if p['packagetype']=='bdist_wheel' and target(p['filename'])]
    print('cp310 x86_64 filenames',[x['filename'] for x in page['urls'] if 'cp310' in x['filename'] and 'x86_64' in x['filename']])
    ck('one target',len(rows),1)
    item=rows[0]
    name=item['filename']
    url=item['url']
    urlok(url,'files.pythonhosted.org')
    ck('URL leaf',urllib.parse.unquote(urllib.parse.urlsplit(url).path.rsplit('/',1)[-1]),name)
    release=item['digests']['sha256']
    print('PyPI reference',name,release,item['size'],item.get('upload_time_iso_8601'),item.get('yanked'),flush=True)
    blob=fetch(url,'files.pythonhosted.org','official.whl')
    ck('wheel bytes',len(blob),item['size'])
    ck('wheel SHA',sha(blob),release)
    checked(blob,release)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        names=z.namelist()
        ck('unique archive paths',len(set(names)),len(names))
        entry='h5py/__init__.py'
        core=[entry,INFO+'METADATA',INFO+'WHEEL']
        ext=sorted(n for n in names if n.startswith('h5py/') and n.endswith('.so'))
        ck('library extensions present',bool(ext),True)
        roles=core+ext
        ck('role files',all(n in names and '..' not in PurePosixPath(n).parts for n in roles),True)
        meta=BytesHeaderParser().parsebytes(z.read(INFO+'METADATA'))
        wheel=BytesHeaderParser().parsebytes(z.read(INFO+'WHEEL'))
        ck('metadata',[meta.get_all('Name'),meta.get_all('Version')],[['h5py'],[VERSION]])
        tags=wheel.get_all('Tag',[])
        print('tags',tags,'build',wheel.get_all('Build',[]))
        ck('wheel target',TAG in tags,True)
        record=z.read(INFO+'RECORD')
        fields=list(csv.reader(io.StringIO(record.decode('utf-8'),newline='')))
        index={n:(dig,size) for n,dig,size in fields}
        ck('unique RECORD',len(index),len(fields))
        declared={}
        text=['role\tmember\tsha256\tbytes']
        for n in roles:
            member=z.read(n)
            rh,sz=index[n]
            ck('RECORD '+n,(record_hash(member),str(len(member))),(rh,sz))
            record_check(member,rh,sz)
            declared[n]=[sha(member),len(member)]
            text.append('\t'.join(['entry' if n==entry else 'extension' if n in ext else 'declaration',
                                   n,sha(member),str(len(member))]))
    ref=dict(project='h5py',version=VERSION,filename=name,tag=TAG,build=wheel.get_all('Build',[]),
             tags=tags,index=INDEX,index_sha256=sha(data),url=url,sha256=release,size=len(blob),
             yanked=item.get('yanked'),source='ORIGINAL_WHEEL',entry=entry,extensions=ext,
             declared=declared,record_in_archive=sha(record),required_subset=None,authorization=False,
             loaded=False,installation_verified=False)
    verify_plan()
    self_pin()
    save('records/members.tsv',('\n'.join(text)+'\n').encode())
    save('REFERENCE_E.json',dump(ref))
    print('REFERENCE',now(),'total',len(roles),'entry',1,'declarations',2,'extensions',len(ext),
          'matched against station',False)
    print('RESULT: PASS')
if __name__=='__main__':main()
