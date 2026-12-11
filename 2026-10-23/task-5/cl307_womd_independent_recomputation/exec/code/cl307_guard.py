"""CL307 guarded writer (SPEC_CL307_v0_3.md section 6 'Before every write').

Every CL307 byte that reaches a file goes through Guard: path confinement (new file under the task root, name starts with
STAND-IN), the /home free-space floor (1,000,000,000,000 B plus pending reservations) checked before the write, and the
pre-write projection of distribution summaries:
  Dist(value, units, stat_id)       a quantile / median / half-sample mode; with <= 4 distinct originating units it is
                                    written only as {statistic, distinct_units, status: '已抑制'};
  Composite(digest, covers, id)     a hash / range / proxy covering one or more Dist; suppressed if any covered Dist is;
  plain numbers are per-window primitive scalars, counts, means or permitted witnesses (callers' responsibility; the
  modules never pass a distribution summary unwrapped).
Text lines (logs, captured stdout/stderr) pass only through an explicit whitelist of formats; anything else is replaced
by a fixed marker with its length.  Failures are reported by type and location, never with values.
"""
import json
import math
import os
import re
import shutil

SUPPRESSED = '已抑制'
MIN_UNITS = 5
HOME_FLOOR = 1_000_000_000_000
NOTE = 'STAND-IN，仅验证流程，无科学含义'


class GuardRefused(RuntimeError):
    pass


class Dist:
    __slots__ = ('value', 'units', 'stat_id')

    def __init__(self, value, units, stat_id):
        self.value, self.units, self.stat_id = value, int(units), str(stat_id)

    def suppressed(self):
        return self.units < MIN_UNITS


class Composite:
    __slots__ = ('value', 'covers', 'stat_id')

    def __init__(self, value, covers, stat_id):
        self.value, self.stat_id = value, str(stat_id)
        self.covers = [c if isinstance(c, (Dist, Composite)) else Dist(None, int(c), stat_id) for c in covers]

    def suppressed(self):
        return any(c.suppressed() for c in self.covers)

    def units(self):
        return min([c.units if isinstance(c, Dist) else c.units() for c in self.covers] or [0])


def marker(stat_id, units):
    return {'statistic': stat_id, 'distinct_units': int(units), 'status': SUPPRESSED}


def project(x, counter=None):
    """Recursively replace suppressed statistics by their marker; unwrap the rest."""
    if isinstance(x, Dist):
        if x.suppressed():
            if counter is not None:
                counter['suppressed'] = counter.get('suppressed', 0) + 1
            return marker(x.stat_id, x.units)
        return project(x.value, counter)
    if isinstance(x, Composite):
        if x.suppressed():
            if counter is not None:
                counter['suppressed'] = counter.get('suppressed', 0) + 1
            return marker(x.stat_id, x.units())
        return project(x.value, counter)
    if isinstance(x, dict):
        return {str(k): project(v, counter) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [project(v, counter) for v in x]
    if hasattr(x, 'item') and not isinstance(x, (str, bytes)):
        try:
            return project(x.item(), counter)
        except Exception:
            pass
    if isinstance(x, float):
        if math.isnan(x):
            return 'NaN'
        if math.isinf(x):
            return 'Infinity' if x > 0 else '-Infinity'
    return x


LINE_OK = [re.compile(p) for p in (
    r'^[0-9T:\-+.,]+ STAND-IN \d+ pass 2 \d+/\d+ windows$',
    r'^[0-9T:\-+.,]+ STAND-IN STAND-IN_(RUN_1|RUN_2|RELABEL) seed \d+ starting, \d+ scenarios$',
    r'^[0-9T:\-+.,]+ STAND-IN STAND-IN_(RUN_1|RUN_2|RELABEL) seed \d+ passed the per-seed checks$',
    r'^CL307-[A-Z0-9_\-]+( [ -~]{0,400})?$',
)]


def safe_line(text):
    t = text.rstrip('\n')
    if any(p.match(t) for p in LINE_OK):
        return t
    return '[withheld line: %d chars]' % len(t)


class Guard:
    def __init__(self, root, reserve_bytes=0, home='/home'):
        self.root = os.path.realpath(root)
        self.reserve = int(reserve_bytes)
        self.home = home
        self.written = []
        self.counter = {}

    def _path(self, name):
        if '/' in name or '\\' in name or not name.startswith('STAND-IN') or name in ('.', '..'):
            raise GuardRefused('file name refused')
        p = os.path.join(self.root, name)
        if os.path.exists(p):
            raise GuardRefused('file exists')
        return p

    def space_ok(self, nbytes):
        try:
            free = shutil.disk_usage(self.home).free
        except OSError:
            return False
        return free - self.reserve - int(nbytes) >= HOME_FLOOR

    def _write(self, name, data):
        p = self._path(name)
        if not self.space_ok(len(data)):
            raise GuardRefused('/home floor would be crossed')
        with open(p, 'xb') as f:
            f.write(data)
        self.written.append((name, len(data)))
        return p

    def json(self, name, obj):
        body = project({'STAND-IN': obj, 'legend': NOTE}, self.counter)
        data = (json.dumps(body, ensure_ascii=False, sort_keys=True, indent=1, allow_nan=False) + '\n').encode('utf-8')
        return self._write(name, data)

    def csv(self, name, header, rows):
        import csv
        import io
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator='\n')
        w.writerow(['STAND-IN|' + h for h in header])
        for r in rows:
            w.writerow([_cell(project(v, self.counter)) for v in r])
        w.writerow(['# ' + NOTE])
        return self._write(name, buf.getvalue().encode('utf-8'))

    def lines(self, name, lines):
        data = ''.join(safe_line(t) + '\n' for t in lines).encode('utf-8')
        return self._write(name, data)


class AppendLog:
    """Line log under the task root; every line passes safe_line and the floor check before the write."""

    def __init__(self, guard, name):
        self.g = guard
        self.path = guard._path(name)
        with open(self.path, 'x', encoding='utf-8') as f:
            f.write('# %s\n' % NOTE)

    def add(self, text):
        line = safe_line(text) + '\n'
        if not self.g.space_ok(len(line)):
            raise GuardRefused('/home floor would be crossed')
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(line)


def _cell(v):
    if isinstance(v, dict) and v.get('status') == SUPPRESSED:
        return '%s:%s(%d)' % (SUPPRESSED, v['statistic'], v['distinct_units'])
    if isinstance(v, float):
        return repr(v)
    return v
