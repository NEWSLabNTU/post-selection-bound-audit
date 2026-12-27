from pathlib import Path
p=Path(__file__).resolve().parent/'classify08.py'
s=p.read_text(encoding='utf-8')
old="""    if ended==b'0\\n' or has(TOP/'CLOSED.json'):return row('CLOSED','original_flow_applies')
"""
new="""    if ended==b'0\\n' and has(TOP/'CLOSED.json'):return row('CLOSED','original_flow_applies')
    if has(TOP/'CLOSED.json'):return row('UNCLEAR','closed_but_exit_not_zero')
"""
assert s.count(old)==1
p.write_bytes(s.replace(old,new).encode())
print('ok')
