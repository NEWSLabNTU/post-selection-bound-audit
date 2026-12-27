from pathlib import Path
root=Path(__file__).parent
for fn in ('records/stress.txt','stress.cs','matched.cs'):
    print(fn)
    for n,line in enumerate((root/fn).read_text(encoding='utf-8-sig').splitlines(),1):
        if fn.endswith('txt') or 'quant(' in line or 'static void Test' in line:
            print(n,line)