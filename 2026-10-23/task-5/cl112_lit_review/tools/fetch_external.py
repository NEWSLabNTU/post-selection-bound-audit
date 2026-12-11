import sys
from pypdf import PdfReader
from probe_access import probe, RAW

name,url=sys.argv[1:3]
record,_=probe(name,url,'pdf')
if record['usable']:
    reader=PdfReader(RAW/(name+'.pdf'))
    (RAW/(name+'_fulltext.txt')).write_text('\n\n'.join('===== PDF PAGE '+str(i+1)+' =====\n'+(p.extract_text() or '') for i,p in enumerate(reader.pages)),encoding='utf-8')
    print('PAGES',len(reader.pages))
