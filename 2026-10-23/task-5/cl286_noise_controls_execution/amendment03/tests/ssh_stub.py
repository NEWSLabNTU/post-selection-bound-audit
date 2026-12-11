#!/usr/bin/python3 -S
"""Local subprocess transport used only by the synthetic end-to-end controller test."""
import os
from pathlib import Path
import shlex
import subprocess
import sys

args=sys.argv[1:]
if os.environ.get('CL286_TEST_SSH_LOG'):
    with Path(os.environ['CL286_TEST_SSH_LOG']).open('a') as stream:stream.write(repr(args)+'\n')
if args[-1]=='nvidia-smi':
    print('synthetic GPU inventory, no devices used')
    raise SystemExit(0)
words=shlex.split(args[-1])
if words[0]=='env':
    while words[1]!='nice':
        key,value=words.pop(1).split('=',1)
        os.environ[key]=value
    words=words[4:]  # env nice -n 19
    os.nice(max(0,19-os.getpriority(os.PRIO_PROCESS,0)))
if len(words)>2 and words[2].endswith('cl286_truth.py'):
    words[2]=str(Path(__file__).with_name('fixture_entry.py'))
    words.insert(1,'-S')  # Ubuntu's system sitecustomize is excluded in this isolated fixture CLI.
    # Larger than a pipe buffer; failure to drain stderr would deadlock this run.
    sys.stderr.write('fixture stderr drained\n'*4000)
    sys.stderr.flush()
rc=subprocess.call(words)
if os.environ.get('CL286_TEST_SSH255')=='1' and any(w.endswith('fixture_entry.py') for w in words):
    rc=255
raise SystemExit(rc)
