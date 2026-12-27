import sys
from lib import *
sys.path[:0] = [str(W / 'new/rehearsal'), str(W / 'new/code')]
import varied41
print(varied41.build(W / 'varied_rrr', 'rrr')['counts'])
