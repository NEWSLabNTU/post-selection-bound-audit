"""Anonymous, code/documentation-only source capture. Never fetch dataset/weight files."""
import urllib.request, urllib.parse, json, pathlib, datetime, hashlib, sys, threading
ROOT = pathlib.Path(__file__).resolve().parent
LOG_LOCK = threading.Lock()
class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if any(x in newurl.lower() for x in ('accounts.google.', '/login', '/signin', 'oauth')):
            raise RuntimeError('Authentication redirect; not followed: ' + newurl.split('?')[0])
        return super().redirect_request(req, fp, code, msg, headers, newurl)
OPENER = urllib.request.build_opener(SafeRedirect())
def fetch(url, relative):
    if pathlib.Path(urllib.parse.urlparse(url).path).suffix.lower() in ('.ckpt','.pth','.pt','.pkl','.tfrecord','.h5','.zip','.tar','.gz','.bin','.safetensors'):
        raise ValueError('Forbidden dataset/weight/archive suffix')
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    dest=ROOT/'sources'/relative
    dest.parent.mkdir(parents=True,exist_ok=True)
    row={'url':url,'access_utc':stamp,'file':str(dest.relative_to(ROOT))}
    try:
        with OPENER.open(urllib.request.Request(url,headers={'User-Agent':'CL193-public-readonly-audit'}),timeout=45) as r:
            data=r.read(8_000_001)
            if len(data)>8_000_000: raise ValueError('Text source too large')
            row['final_url']=r.url
        dest.write_bytes(data)
        row['sha256']=hashlib.sha256(data).hexdigest()
        row['status']='read'
    except Exception as e:
        row['status']='unread';row['error']=str(e)
    with LOG_LOCK:
        with (ROOT/'source_access.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
    return row
if __name__=='__main__':
    if sys.argv[1]=='--batch':
        import concurrent.futures
        jobs=json.loads((ROOT/sys.argv[2]).read_text(encoding='utf8'))
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            for row in pool.map(lambda pair:fetch(*pair),jobs): print(json.dumps(row,ensure_ascii=False))
    else:
        print(json.dumps(fetch(sys.argv[1],sys.argv[2]),ensure_ascii=False))
