from r4_boundary_fetch import get
from probe_access import probe,RAW
from pypdf import PdfReader
from concurrent.futures import ThreadPoolExecutor
def mdpi():
 n='r4_atten';r,_=probe(n,'https://mdpi-res.com/d_attachment/sensors/sensors-26-00479/article_deploy/sensors-26-00479.pdf','pdf')
 if r['usable']:
  d=PdfReader(RAW/(n+'.pdf'));(RAW/(n+'_fulltext.txt')).write_text('\n\n'.join(f'===== PDF PAGE {i+1} =====\n'+p.extract_text() for i,p in enumerate(d.pages)),encoding='utf8')
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=3) as p:
  list(p.map(get,['2410.19639','2509.10080','2107.10297']))
 mdpi()
