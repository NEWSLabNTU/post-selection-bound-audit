"""Standard-library diagnostic for writing harness v2: what Python 3.10.12 itself prints and traces.  It runs no package or harness code and judges nothing.

(1) repr of the exceptions json and the interpreter raise for a few literal inputs;
(2) which lines a tracer sees for small functions of three shapes: return in an except block, return last in a while body, exception caught around a loop."""
import json, os, sys, tempfile

print('python', sys.version.split()[0])
for label, text in (('empty', ''), ('cut string', '{"state":"completed_'), ('brace', '{'), ('deep', '[' * 30000 + ']' * 30000),
                    ('two documents', '{"state":"completed_finished","result":{"terminal_state":"finished"}}' * 2)):
    try:
        json.loads(text)
        print('MESSAGE', label, 'no exception')
    except Exception as e:
        print('MESSAGE', label, repr(e))
try:
    bytes([255, 254, 123, 125]).decode('utf-8')
except Exception as e:
    print('MESSAGE not utf-8', repr(e))
try:
    int('garbage')
except Exception as e:
    print('MESSAGE int', repr(e))
try:
    'a' + None
except Exception as e:
    print('MESSAGE concat', repr(e))


def in_except(x):
    try:
        if x == 0:
            return 'a'
        v = {'k': 1}[x]
    except KeyError as exc:
        return 'hold %r' % (exc,)
    except Exception:
        return 'other'
    return v


def loop(n):
    try:
        i = 0
        while True:
            i += 1
            if i > 5:
                break
            if i == n:
                i = -i
                return i
            abs(i)
            if i + 10 == n:
                i = 0
                return i
    except Exception as exc:
        i = repr(exc)
        return i
    return 'after'


def traced(fn, arg):
    out = []

    def local(frame, event, value):
        if event == 'line':
            out.append(frame.f_lineno - fn.__code__.co_firstlineno)
        elif event == 'return':
            out.append(('return', frame.f_lineno - fn.__code__.co_firstlineno, value))
        elif event == 'exception':
            out.append(('exception', frame.f_lineno - fn.__code__.co_firstlineno, repr(value[1])))
        return local

    sys.settrace(lambda frame, event, value: local if frame.f_code is fn.__code__ else None)
    try:
        fn(arg)
    finally:
        sys.settrace(None)
    print('TRACE', fn.__name__, repr(arg), out)


for a in (0, 'k', 'z', []):
    traced(in_except, a)
for a in (2, 12, 99, 'x'):
    traced(loop, a)
