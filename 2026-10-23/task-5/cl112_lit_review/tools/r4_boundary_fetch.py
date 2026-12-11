from probe_access import probe,RAW
from pypdf import PdfReader
from concurrent.futures import ThreadPoolExecutor
def get(pid):
 n='paper_'+pid
 rec,_=probe(n,'https://arxiv.org/pdf/'+pid,'pdf')
 if rec['usable']:
  d=PdfReader(RAW/(n+'.pdf'))
  (RAW/(n+'_fulltext.txt')).write_text('\n\n'.join(f'===== PDF PAGE {i+1} =====\n'+p.extract_text() for i,p in enumerate(d.pages)),encoding='utf8')
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(get,['2607.09741','2507.08563','2609.04364']))
