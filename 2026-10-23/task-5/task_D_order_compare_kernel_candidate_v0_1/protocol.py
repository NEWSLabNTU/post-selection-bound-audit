"""Fixed stdout protocol; no network or Linux calls on import."""
import base64
import hashlib
import json

ALLOWED = ('result.json', 'checks.json', 'events.jsonl', 'native.log')
FILE_LIMIT = 8 * 1024**2
TOTAL_LIMIT = 32 * 1024**2
LINE_LIMIT = 96 * 1024
WIRE_LIMIT = 48 * 1024**2
PREFIX = b'CL52K '


class Receiver:
    def __init__(self):
        self.files = {}; self.metadata = []; self.current = None
        self.buffer = bytearray(); self.wire_bytes = 0; self.total = 0
        self.final = None

    def feed(self, data):
        if not isinstance(data, bytes): raise TypeError('bytes required')
        self.wire_bytes += len(data)
        if self.wire_bytes > WIRE_LIMIT: raise ValueError('wire cap')
        self.buffer.extend(data)
        while b'\n' in self.buffer:
            line, _, rest = self.buffer.partition(b'\n'); self.buffer = bytearray(rest)
            if len(line) > LINE_LIMIT: raise ValueError('line cap')
            self._line(bytes(line))
        if len(self.buffer) > LINE_LIMIT: raise ValueError('unterminated line cap')

    def _line(self, line):
        if not line.startswith(PREFIX): raise ValueError('unexpected stdout')
        row = json.loads(line[len(PREFIX):])
        if not isinstance(row, dict): raise ValueError('object frame required')
        if self.final is not None: raise ValueError('data after final')
        self.metadata.append(row)  # Retain unknown metadata; it cannot imply success.
        kind = row.get('kind')
        if kind == 'observation':
            if self.current is not None: raise ValueError('observation inside file')
            # An observation is never a final acceptance or a file.
            return
        if kind == 'begin':
            name = row.get('name')
            if self.current is not None or name not in ALLOWED or name in self.files:
                raise ValueError('path/name/duplicate/interleaved file')
            if len(self.files) >= 4: raise ValueError('file count cap')
            self.current = (name, bytearray())
        elif kind == 'data':
            if self.current is None: raise ValueError('data without file')
            decoded = base64.b64decode(row['base64'], validate=True)
            name, content = self.current
            if len(content) + len(decoded) > FILE_LIMIT or self.total + len(decoded) > TOTAL_LIMIT:
                raise ValueError('actual received byte cap')
            content.extend(decoded); self.total += len(decoded)
        elif kind == 'end':
            if self.current is None: raise ValueError('end without file')
            name, content = self.current
            digest = hashlib.sha256(content).hexdigest()
            if row.get('name') != name or row.get('bytes') != len(content) or row.get('sha256') != digest:
                raise ValueError('actual length/hash mismatch')
            self.files[name] = {'bytes': bytes(content), 'sha256': digest, 'size': len(content)}
            self.current = None
        elif kind == 'final':
            if self.current is not None: raise ValueError('incomplete file')
            actual = {n: {'bytes': v['size'], 'sha256': v['sha256']} for n, v in self.files.items()}
            if row.get('files') != actual or row.get('total_bytes') != self.total:
                raise ValueError('final inventory mismatch')
            self.final = row
        else:
            raise ValueError('unknown frame kind (raw frame retained)')

    def finish(self):
        if self.buffer or self.current is not None or self.final is None:
            raise ValueError('incomplete transport/final frame')
        return self.files


def frames(files, observation):
    if not set(files).issubset(ALLOWED) or len(files) > 4: raise ValueError('fixed filenames only')
    total = sum(len(v) for v in files.values())
    if total > TOTAL_LIMIT or any(len(v) > FILE_LIMIT for v in files.values()): raise ValueError('sender cap')
    inventory = {}
    for name, content in files.items():
        yield {'kind': 'begin', 'name': name}
        for pos in range(0, len(content), 48 * 1024):
            yield {'kind': 'data', 'base64': base64.b64encode(content[pos:pos+48*1024]).decode('ascii')}
        entry = {'bytes': len(content), 'sha256': hashlib.sha256(content).hexdigest()}
        inventory[name] = entry
        yield {'kind': 'end', 'name': name, **entry}
    yield {'kind': 'final', 'files': inventory, 'total_bytes': total, 'observation': observation}


def encode(row):
    return PREFIX + json.dumps(row, ensure_ascii=True, separators=(',', ':')).encode() + b'\n'
