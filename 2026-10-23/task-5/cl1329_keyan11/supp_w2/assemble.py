# -*- coding: utf-8 -*-
"""Fill the reply template with the table fragments written by w2_tables.py.
Usage: python -B assemble.py <template> <fragments> <output> <clock text>
The clock text is passed in from a clock read made by the caller in the same call.
"""
import re
import sys
from pathlib import Path


def main(template, fragments, output, clock):
    text = Path(template).read_text(encoding='utf-8').replace('\r\n', '\n')
    parts = re.split(r'^<!--([A-Z0-9]+)-->\n', Path(fragments).read_text(encoding='utf-8'), flags=re.M)
    if parts[0].strip():
        raise SystemExit('unexpected text before the first fragment')
    blocks = {name: body.strip('\n') + '\n' for name, body in zip(parts[1::2], parts[2::2])}
    blocks['CLOCK'] = clock
    wanted = set(re.findall(r'\{\{([A-Z0-9]+)\}\}', text))
    if wanted != set(blocks):
        raise SystemExit('placeholders %r, fragments %r' % (sorted(wanted), sorted(blocks)))
    for name, body in blocks.items():
        if text.count('{{%s}}' % name) != 1:
            raise SystemExit('placeholder %s must occur once' % name)
        text = text.replace('{{%s}}' % name, body)
    with open(output, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('written', len(text.encode('utf-8')), 'bytes')


if __name__ == '__main__':
    if len(sys.argv) != 5:
        raise SystemExit('usage')
    main(*sys.argv[1:])
