from pathlib import Path
import difflib
D=Path(__file__).resolve().parent
old=(D/'permission_scan_v2.py').read_text()
before="""            m=re.search(r'\\b'+key+r'\\s*:\\s*',mask[start:end])
            if m:
                offset=start+m.start()
                colon=mask.index(':',offset)+1
"""
after="""            matches=list(re.finditer(r'(?:"'+key+r'"|\\b'+key+r')\\s*:',code[start:end]))
            m=next((m for m in matches if mask[start+m.end()-1]==':'),None)
            if m:
                colon=start+m.end()
"""
if before not in old:raise ValueError('edit anchor missing')
new=old.replace(before,after).replace("PERMISSION_SCANNER_CHECKS.json","PERMISSION_SCANNER_CHECKS_r3.json")
with (D/'permission_scan_v3.py').open('x') as f:f.write(new)
with (D/'SCANNER_FIX.diff').open('x') as f:f.write(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'v2','v3')))
