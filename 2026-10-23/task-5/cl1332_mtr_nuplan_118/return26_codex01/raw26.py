from pathlib import Path
base=Path(__file__).resolve().parent
with (base/'records/raw.txt').open('x',encoding='utf-8') as out:
    for n,line in enumerate(Path('cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md').read_text('utf-8-sig').splitlines(),1):
        if 'prod_formal_s08.json' in line or 'prod_certificate_s08.json' in line: print(n,line,file=out)
    for n,line in enumerate((base/'scope26.py').read_text('utf-8').splitlines(),1):
        if 74<=n<=77:print(n,line,file=out)
