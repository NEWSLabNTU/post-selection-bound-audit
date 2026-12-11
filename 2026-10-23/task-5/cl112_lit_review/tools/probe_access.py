import concurrent.futures
import datetime
import json
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / 'raw'
RAW.mkdir(exist_ok=True)
TZ = datetime.timezone(datetime.timedelta(hours=8))

def probe(name, url, kind='text'):
    attempts = []
    payload = None
    for attempt in range(1, 6):
        stamp = datetime.datetime.now(TZ).isoformat(timespec='seconds')
        try:
            request = urllib.request.Request(url, headers={'User-Agent': 'CL112-Literature-Audit/2.0'})
            with urllib.request.urlopen(request, timeout=45) as response:
                body = response.read()
                status = response.status
                content_type = response.headers.get('Content-Type', '')
                final_url = response.url
            suffix = '.pdf' if body.startswith(b'%PDF') else '.json' if kind == 'json' else '.txt'
            (RAW / (name + suffix)).write_bytes(body)
            valid = bool(body)
            if kind == 'json':
                payload = json.loads(body)
            elif kind == 'atom':
                valid = b'http://www.w3.org/2005/Atom' in body and b'<feed' in body
            elif kind == 'pdf':
                valid = body.startswith(b'%PDF')
            attempts.append({'time': stamp, 'attempt': attempt, 'status': status, 'content_type': content_type, 'bytes': len(body), 'final_url': final_url, 'usable': valid})
            break
        except urllib.error.HTTPError as error:
            detail = error.read().decode('utf-8', errors='replace')
            (RAW / (name + '_error.txt')).write_text(detail, encoding='utf-8')
            attempts.append({'time': stamp, 'attempt': attempt, 'status': error.code, 'error': str(error), 'usable': False})
            if error.code == 429 and attempt < 5:
                time.sleep(2 ** attempt)
                continue
            break
        except Exception as error:
            attempts.append({'time': stamp, 'attempt': attempt, 'status': None, 'error': str(error), 'usable': False})
            break
    record = {'name': name, 'url': url, 'attempts': attempts, 'usable': attempts[-1]['usable']}
    (RAW / (name + '_probe.json')).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(record, ensure_ascii=False), flush=True)
    return record, payload

def main():
    query = urllib.parse.quote('all:"agent selection" AND all:trajectory')
    items = [
        ('arxiv_abs', 'https://arxiv.org/abs/2207.03586', 'text'),
        ('arxiv_pdf', 'https://arxiv.org/pdf/2207.03586', 'pdf'),
        ('arxiv_api_http', 'http://export.arxiv.org/api/query?search_query=' + query + '&max_results=50', 'atom'),
        ('arxiv_api_https', 'https://export.arxiv.org/api/query?search_query=' + query + '&max_results=50', 'atom'),
        ('s2_search', 'https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100', 'json'),
        ('s2_citations', 'https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000', 'json'),
        ('s2_references', 'https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000', 'json'),
        ('openalex_search', 'https://api.openalex.org/works?search=CausalAgents&per-page=30', 'json'),
        ('optional_s2_web', 'https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance', 'text'),
        ('optional_scholar', 'https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction', 'text'),
        ('optional_openreview', 'https://openreview.net', 'text'),
        ('optional_cvf', 'https://openaccess.thecvf.com', 'text'),
        ('optional_ieee', 'https://ieeexplore.ieee.org', 'text'),
        ('optional_acm', 'https://dl.acm.org', 'text'),
    ]
    records = []
    oa = None
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(probe, *item): item[0] for item in items}
        for future in concurrent.futures.as_completed(futures):
            record, payload = future.result()
            records.append(record)
            if record['name'] == 'openalex_search':
                oa = payload
    if oa and oa.get('results'):
        candidate = next((w for w in oa['results'] if 'CausalAgents' in w.get('title', '')), None)
        if candidate:
            wid = candidate['id'].rsplit('/', 1)[-1]
            for item in [
                ('openalex_record', 'https://api.openalex.org/works/' + wid, 'json'),
                ('openalex_citations', 'https://api.openalex.org/works?filter=cites:' + wid + '&per-page=30', 'json'),
            ]:
                record, _ = probe(*item)
                records.append(record)
    (RAW / 'access_probes.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')

if __name__ == '__main__':
    main()
