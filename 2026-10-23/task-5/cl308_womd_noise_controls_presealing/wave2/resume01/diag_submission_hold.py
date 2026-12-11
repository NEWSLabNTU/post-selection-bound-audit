"""Diagnosis for note 02 r2 B.2 of make_submission_hold.py's SyntaxError (line 46).  Raw values only.  The script is not run."""
import ast
import hashlib
import pathlib
import sys

p = pathlib.Path(__file__).resolve().parent / 'make_submission_hold.py'
b = p.read_bytes()
print('python', sys.version.replace('\n', ' '))
print('sha256', hashlib.sha256(b).hexdigest(), 'bytes', len(b))
try:
    text = b.decode('utf-8', 'strict')
    print('strict utf-8 decode: no exception, characters', len(text))
except UnicodeDecodeError as e:
    text = ''
    print('strict utf-8 decode raised', e)
lines = b.split(b'\n')
print('line 46 bytes', len(lines[45]), 'first', lines[45][:24].hex(), 'bytes 506-518', lines[45][506:518].hex())
print('lines over 512 bytes', [(i + 1, len(x)) for i, x in enumerate(lines) if len(x) > 512])
try:
    ast.parse(text)
    print('ast.parse of the decoded text: no exception')
except SyntaxError as e:
    print('ast.parse of the decoded text raised', repr(e))
