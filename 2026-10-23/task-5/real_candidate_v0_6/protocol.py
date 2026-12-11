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

# Failure evidence uses the same filenames and framing, never a success result.
DIAGNOSTIC_SCHEMA = 'cl52-failure-evidence-v1'
FRAGMENT = 64 * 1024


class Capture:
    """Hash every byte actually read; bounded retained bytes are not total output."""
    def __init__(self, limit):
        self.limit = limit; self.data = bytearray(); self.count = 0
        self.digest = hashlib.sha256(); self.eof = False

    def add(self, data):
        self.count += len(data); self.digest.update(data)
        self.data.extend(data[:max(0, self.limit-len(self.data))])
        return self.count <= self.limit

    def facts(self):
        return {'received_bytes': self.count, 'received_sha256': self.digest.hexdigest(),
                'retained_bytes': len(self.data), 'retained_sha256': hashlib.sha256(self.data).hexdigest(),
                'retention_truncated': self.count != len(self.data), 'eof_observed': self.eof,
                'total_child_output_bytes': self.count if self.eof else None}


def byte_facts(data, eof=False):
    c = Capture(len(data)); c.add(data); c.eof = eof
    return c.facts()


def child_facts(row):
    """Extract facts before touching protocol. Missing identity/exit stays unknown."""
    return {**{k: row.get(k) for k in ('pid', 'identity', 'identity_error', 'exit_code',
             'started_ns', 'finished_ns', 'seconds', 'argv_sha256', 'capture_error',
             'exit_observation_error', 'handle_close_errors')},
            'exit_code_unknown': row.get('exit_code') is None,
            'streams': {n: row.get('streams', {}).get(n, byte_facts(row.get(n, b'')))
                        for n in ('stdout', 'stderr')}}


def fragment(data, allowance=2*FRAGMENT):
    """Original bytes, encoded losslessly; offsets identify omitted middle bytes."""
    if len(data) <= allowance:parts = [(0, data)]
    else:
        count=min(allowance,2*FRAGMENT);head=(count+1)//2;tail=count//2
        parts=[(0,data[:head])]+([(len(data)-tail,data[-tail:])] if tail else [])
    return {'available_bytes': len(data), 'available_sha256': hashlib.sha256(data).hexdigest(),
            'fragment_truncated': sum(len(raw) for _,raw in parts) != len(data),
            'parts': [{'offset': offset, 'bytes': len(raw), 'base64': base64.b64encode(raw).decode('ascii')}
                      for offset, raw in parts]}


def failure_files(layer, row=None, receiver=None, execution_error=None, protocol_error=None, context=None):
    """Only memory/known buffers. No fork, exec, files, cleanup or fabricated reports."""
    row = row or {}; observed = child_facts(row)
    recovered = {} if receiver is None else {n: v['bytes'] for n, v in receiver.files.items()}
    upstream = None
    if 'result.json' in recovered:
        try:
            value = json.loads(recovered['result.json'])
            if isinstance(value, dict) and value.get('schema') == DIAGNOSTIC_SCHEMA: upstream = value
        except (ValueError, UnicodeError): pass
    record = {'schema': DIAGNOSTIC_SCHEMA, 'report_origin': 'outer_failure_diagnostic',
              'status': 'FAILED_DIAGNOSTIC', 'layer': layer, 'child': observed,
              'execution_error': execution_error, 'protocol_error': protocol_error,
              'context': context, 'upstream_diagnostic': upstream,
              'worker_report_complete': False, 'cleanup_claim': 'UNKNOWN_UNLESS_EXPLICIT_OBSERVED_CONTEXT'}
    # Lossless whole buffers when they fit the existing native.log file cap.
    # Reserve JSON overhead, accounting for base64 expansion. Prefer stderr and
    # complete files over duplicating their enclosing wire stream.
    remaining=(FILE_LIMIT-64*1024)*3//4
    def keep(data):
        nonlocal remaining
        value=fragment(data,remaining)
        remaining-=sum(part['bytes'] for part in value['parts'])
        return value
    raw = {'streams': {'stderr': keep(row.get('stderr', b''))},
           'complete_received_files': {n: keep(v) for n,v in recovered.items()}}
    if receiver is not None and receiver.current is not None:
        raw['incomplete_file'] = {'name': receiver.current[0], 'content': keep(bytes(receiver.current[1]))}
    raw['streams']['stdout']=keep(row.get('stdout', b''))
    def pack(value): return json.dumps(value, ensure_ascii=True, separators=(',', ':')).encode('ascii')
    encoded = pack(record)
    if len(encoded) > FILE_LIMIT:
        # Preserve the exact available upstream report as fragments, never relabel it complete.
        record['upstream_diagnostic'] = None
        record['upstream_metadata_omitted_due_to_cap'] = True
        encoded = pack(record)
    files = {'result.json': encoded,
             'checks.json': pack({'status': 'FAILED_DIAGNOSTIC', 'schema': DIAGNOSTIC_SCHEMA,
                                 'scientific_result': False, 'layer': layer}),
             'native.log': pack(raw)}
    if any(len(v) > FILE_LIMIT for v in files.values()) or sum(map(len, files.values())) > TOTAL_LIMIT:
        raise ValueError('bounded failure evidence cap; no success report')
    return files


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
