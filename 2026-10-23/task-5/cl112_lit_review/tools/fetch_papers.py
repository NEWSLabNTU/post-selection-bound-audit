import concurrent.futures
import json
import pathlib
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pypdf import PdfReader
from probe_access import probe, ROOT, RAW

def fetch(arxiv_id):
    name='paper_'+arxiv_id
    meta={'arxiv':arxiv_id,'url':'https://arxiv.org/abs/'+arxiv_id}
    if '--pdf-only' in sys.argv:
        rec={'usable':False}
        for source in ['arxiv','openalex']:
            path=RAW/('facet_results_'+source+'.json')
            if path.exists():
                for row in json.loads(path.read_text(encoding='utf-8')):
                    for entry in row['results']:
                        if arxiv_id in entry.get('url',''):
                            meta.update(entry)
    else:
        rec,_=probe(name+'_metadata','https://export.arxiv.org/api/query?id_list='+arxiv_id,'atom')
    if rec['usable']:
        ns={'a':'http://www.w3.org/2005/Atom','x':'http://arxiv.org/schemas/atom'}
        e=ET.fromstring((RAW/(name+'_metadata.txt')).read_bytes()).find('a:entry',ns)
        if e is not None:
            for key,tag in [('title','a:title'),('published','a:published'),('updated','a:updated'),('abstract','a:summary'),('journal_ref','x:journal_ref'),('doi','x:doi'),('comment','x:comment')]:
                meta[key]=' '.join(e.findtext(tag,'',ns).split())
            meta['authors']=[a.findtext('a:name','',ns) for a in e.findall('a:author',ns)]
    pdfrec,_=probe(name,'https://arxiv.org/pdf/'+arxiv_id,'pdf')
    meta['pdf_probe']=pdfrec
    if pdfrec['usable']:
        try:
            reader=PdfReader(RAW/(name+'.pdf'))
            meta['pages']=len(reader.pages)
            text='\n\n'.join('===== PDF PAGE '+str(i+1)+' =====\n'+(p.extract_text() or '') for i,p in enumerate(reader.pages))
            (RAW/(name+'_fulltext.txt')).write_text(text,encoding='utf-8')
        except Exception as error:
            meta['extraction_error']=str(error)
    (RAW/(name+'_info.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
    print('PAPER',arxiv_id,meta.get('title'),meta.get('pages'),flush=True)

if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(fetch,[a for a in sys.argv[1:] if not a.startswith('--')]))
