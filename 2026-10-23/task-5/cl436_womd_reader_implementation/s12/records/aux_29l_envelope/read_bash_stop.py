"""Extract the raw MSYS startup lines from the saved first local check."""
from pathlib import Path

A = Path(__file__).resolve().parent / 'records'
text = (A / 'envelope.stdout.txt').read_text(encoding='utf-8')
for line in text.splitlines():
    if 'NtCreateDirectoryObject' in line:
        print(line.split('Stack trace:', 1)[0].rstrip())
print((A / 'envelope.exit.txt').read_text(encoding='utf-8'), end='')
