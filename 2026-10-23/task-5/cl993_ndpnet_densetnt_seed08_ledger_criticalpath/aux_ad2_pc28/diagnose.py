"""Print only source lines associated with the two observed method tokens."""
from pathlib import Path
p = Path(__file__).parent
for name, fields in (('ad2_join.py',('needed =','remaining =','needed.remove(', 'remaining.remove(')),
                     ('scan.py',('forbidden=', 'call=getattr(', 'if call in forbidden:', 'hits.append('))):
    for number, line in enumerate((p/name).read_text(encoding='utf-8').splitlines(),1):
        if any(word in line for word in fields):
            print(name, number, line)
