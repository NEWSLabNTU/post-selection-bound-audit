"""Write the fileContent field of a saved Drive read_file_content result (JSON) to a UTF-8 text file.
usage: python -B extract_ledger_text.py SAVED_JSON OUT_TXT
Prints the character count, line count and SHA-256 of the written bytes.
"""
import hashlib
import json
import sys
from pathlib import Path


def main(src, dst):
    doc = json.loads(Path(src).read_text(encoding='utf-8'))
    text = doc['fileContent']
    out = Path(dst)
    if out.exists():
        raise SystemExit('refusing to overwrite %s' % out)
    data = text.encode('utf-8')
    out.write_bytes(data)
    print('title=%s' % doc.get('title'))
    print('chars=%d lines=%d bytes=%d sha256=%s' % (len(text), text.count('\n') + 1, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
