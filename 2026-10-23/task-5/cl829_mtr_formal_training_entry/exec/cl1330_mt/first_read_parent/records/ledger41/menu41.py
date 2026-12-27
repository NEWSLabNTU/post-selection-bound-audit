"""Memory of one kept action list, by tracemalloc; scaled to the registered number of actions."""
import tracemalloc
import fx41
from fit29 import native
slots, outs = tuple('s%02d' % i for i in range(32)), tuple('c%03d' % i for i in range(239))
tracemalloc.start()
m = native.menu(slots, outs)
b = tracemalloc.get_traced_memory()[0]
print('actions %d, bytes %d, per action %.1f, for 3,150,786 actions %.0f MB' % (len(m), b, b / len(m), b / len(m) * 3150786 / 1e6))
