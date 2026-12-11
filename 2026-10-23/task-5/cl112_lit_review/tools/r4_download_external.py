# -*- coding: utf-8 -*-
import concurrent.futures,json
from probe_access import probe,RAW
from pypdf import PdfReader
items=[('r4_50','https://irjiet.com/common_src/article_file/IRJIET1060011780650244.pdf'),('r4_51','https://www.mdpi.com/2504-446X/9/12/826/pdf?version=1764332513'),('r4_52','https://www.nature.com/articles/s41598-025-97244-4.pdf'),('r4_68','https://www.mdpi.com/1424-8220/26/15/4692/pdf?version=1784813908'),('r4_46_final','https://openreview.net/pdf?id=Deic1dC9fU'),('r4_40','https://ietresearch.onlinelibrary.wiley.com/doi/pdf/10.1049/itr2.12502')]
def get(item):
 n,u=item;r,_=probe(n,u,'pdf')
 if r['usable']:
  d=PdfReader(RAW/(n+'.pdf'));(RAW/(n+'_fulltext.txt')).write_text('\n\n'.join(f'===== PDF PAGE {i+1} =====\n'+p.extract_text() for i,p in enumerate(d.pages)),encoding='utf8');print(n,len(d.pages),flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:list(p.map(get,items))
