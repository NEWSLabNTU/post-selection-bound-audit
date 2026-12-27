import threading
from lib import *
print(sys.version, sys.getwindowsversion())
ALL = 7      # share read, write, delete


def two_names(base, out):
    put(base / 'one/a_first.txt', b'q' * 100); os.link(base / 'one/a_first.txt', base / 'one/b_second.txt')
    put(base / 'two/x.txt'); put(base / 'three/y.txt')


print('A  a file with two names in the list, a reader (sharing everything) has it open while it goes')
x = world('A', two_names, ['one', 'two', 'three'])
at_removal(x, 'a_first.txt', lambda: setattr(x, 'h', handle(x.base / 'one/a_first.txt', share=ALL)))
go(x); close(x.h)
print('   there:', [e for e in ('one', 'two', 'three') if (x.base / e).exists()])

print('B  a file with two names in the list, somebody else takes one of the names away in the middle')
x = world('B', two_names, ['one', 'two', 'three'])
at_removal(x, 'a_first.txt', lambda: os.unlink(x.base / 'one/a_first.txt'))
go(x)
print('   there:', [e for e in ('one', 'two', 'three') if (x.base / e).exists()])

print('C  an existing file of an entry gets new content after the second count')
x = world('C', lambda b, o: (put(b / 'one/a.txt'), put(b / 'one/results.txt', b'old')), ['one'])
at_removal(x, 'a.txt', lambda: put(x.base / 'one/results.txt', b'a new result, much longer, written meanwhile'))
go(x)
print('   results.txt there:', (x.base / 'one/results.txt').exists())

print('C2 an existing file is written anew with the same length after the first look, before the count at its turn')
x = world('C2', lambda b, o: (put(b / 'one/a.txt'), put(b / 'two/results.txt', b'old')), ['one', 'two'])
at_removal(x, 'a.txt', lambda: put(x.base / 'two/results.txt', b'NEW'))
go(x)
print('   results.txt there:', (x.base / 'two/results.txt').exists())

print('G  a whole entry is taken away by somebody else before its turn')
x = world('G', lambda b, o: (put(b / 'one/a.txt'), put(b / 'two.dat'), put(b / 'three/c.txt')), ['one', 'two.dat', 'three'])
at_removal(x, 'a.txt', lambda: os.unlink(x.base / 'two.dat'))
go(x)
print('   there:', [e for e in ('one', 'two.dat', 'three') if (x.base / e).exists()])
