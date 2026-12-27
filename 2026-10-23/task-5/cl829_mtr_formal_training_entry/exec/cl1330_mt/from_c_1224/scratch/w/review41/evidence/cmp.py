"""Records and joint members of a run of mut.py against the separately made ones of the ready folder direct_01/same. Usage: cmp.py <mutation> <scenario>_01"""
import sys
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W / 'snap/first_read_parent/rehearsal'))
import direct41
run = W / 'm' / sys.argv[1] / 'r' / sys.argv[2] / 'root'
print('CMP', sys.argv[1], 'bad =', direct41.compare(run, W.parents[1] / 'run41/v2/direct_01/same', True))
