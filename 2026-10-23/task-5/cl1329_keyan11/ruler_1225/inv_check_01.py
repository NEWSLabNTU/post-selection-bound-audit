"""PC check of inv_01 output (research 11, 2026-12-25).  Refuses unless every line has one of the allowed shapes and,
after the JSON-quoted names are taken out, carries no decimal number, no exponent and no word that is not a type name,
a field name of this format or an integer count.  A quoted name that looks like a decimal number is refused too.
usage: python -I -B inv_check_01.py <inv output>   -> CHECK PASS / CHECK REFUSED <line number> <reason>"""
import json
import re
import sys

QUOTED = re.compile(r'"(?:[^"\\]|\\.)*"')
HEX = re.compile(r'sha256=[0-9a-f]{64}')
TOKEN = re.compile(r'^(?:[A-Z]+|[A-Za-z_][A-Za-z0-9_]*=\d+|\[?@,?\]?|\[\]|dtype=[<>|=][a-zA-Z]\d*(?:,[<>|=][a-zA-Z]\d*)*|ndim=\d+(?:/\d+)*'
                   r'|shape=(?:\d+(?:x\d+)*|scalar)|(?:file|dir|link)|[A-Z]{2,4}(?:_[a-z0-9]+)?|\$row|\$'
                   r'|(?:\$|\$row)(?:/\*|/@|\[\]|\[\d+\])*|errno=(?:None|\d+)|[A-Za-z]+Error|[A-Za-z]+Exception|\d+'
                   r'|(?:null|bool|int|float|str|list|dict|other|tuple)=\d+)$')
PREFIX = ('DIR ', 'ENTRY ', 'FILE ', 'ROWS ', 'SIG ', 'ARR ', 'ARRAY ', 'CSVCOLS ', 'TRUNC ', 'ERR ', 'END', 'STEP ',
          'DATE ', 'RC ', '[ssh_log]', 'LABEL ')
SKIP = ('STEP ', 'DATE ', 'RC ', '[ssh_log]')


def check(text):
    n_end = 0
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.startswith(SKIP):
            continue
        if not line.startswith(PREFIX):
            return i, 'prefix'
        if line == 'END':
            n_end += 1
            continue
        names = QUOTED.findall(line)
        for q in names:
            s = json.loads(q)
            if re.search(r'\d\.\d|\de[+-]?\d', s):
                return i, 'decimal-looking name'
        rest = HEX.sub('sha256=HEX', QUOTED.sub('@', line))
        if re.search(r'\d\.\d|\d[eE][+-]?\d', rest):
            return i, 'decimal outside names'
        toks = rest.split()
        for t in toks[1:]:
            if t in ('@', 'sha256=HEX') or t.startswith('$') and '@' in t:
                continue
            if not TOKEN.match(t):
                return i, 'token ' + t[:40]
    if n_end != 1:
        return 0, 'END count %d' % n_end
    return None


if __name__ == '__main__':
    r = check(open(sys.argv[1], encoding='utf-8', errors='replace').read())
    if r:
        print('CHECK REFUSED %d %s' % r)
        sys.exit(2)
    print('CHECK PASS')
