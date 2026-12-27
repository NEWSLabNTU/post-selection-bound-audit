"""Print, from this session's own record, every string that contains one of the given phrases.

Purpose: copy the owner's words (relayed by the main chat in cross-session notes) into a snapshot file
without retyping them. Reads only the session record given as argv[1]. Writes argv[2] (refuses to overwrite).
Usage: python extract_owner_words.py SESSION.jsonl OUT.txt PHRASE [PHRASE ...]
"""
import json
import os
import sys


def walk(x, out):
    if isinstance(x, str):
        out.append(x)
    elif isinstance(x, dict):
        for v in x.values():
            walk(v, out)
    elif isinstance(x, list):
        for v in x:
            walk(v, out)


def main(argv):
    src, dst, phrases = argv[1], argv[2], argv[3:]
    if os.path.exists(dst):
        print('refused: output exists')
        return 2
    seen, lines = set(), []
    with open(src, encoding='utf-8') as f:
        for n, raw in enumerate(f, 1):
            if not any(p in raw for p in phrases):
                continue
            try:
                obj = json.loads(raw)
            except ValueError:
                continue
            strs = []
            walk(obj, strs)
            for s in strs:
                hit = [p for p in phrases if p in s]
                if not hit or s in seen:
                    continue
                seen.add(s)
                lines.append('=== record line %d | type %s | timestamp %s | length %d | phrases %s'
                             % (n, obj.get('type'), obj.get('timestamp'), len(s), ' ; '.join(hit)))
                lines.append(s[:12000])
                lines.append('')
    with open(dst, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('strings found: %d; written %s' % (len(seen), dst))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
