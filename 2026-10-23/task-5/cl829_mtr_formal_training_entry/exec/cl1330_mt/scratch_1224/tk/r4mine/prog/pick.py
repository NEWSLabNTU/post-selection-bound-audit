"""The rows of one file whose ids are in another. Usage: pick.py <ids from> <rows> <out>"""
import json, sys
from pathlib import Path
w = {json.loads(x)['id'] for x in Path(sys.argv[1]).read_text().splitlines()}
r = [x for x in Path(sys.argv[2]).read_text().splitlines() if json.loads(x)['id'] in w]
Path(sys.argv[3]).write_text('\n'.join(r) + '\n', newline='\n')
print(len(r))
