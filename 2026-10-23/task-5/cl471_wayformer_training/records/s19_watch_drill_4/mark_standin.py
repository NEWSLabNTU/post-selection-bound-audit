import sys
open(sys.argv[1], 'x').close()
sys.stdin.buffer.read()
print('PROBE {}')
