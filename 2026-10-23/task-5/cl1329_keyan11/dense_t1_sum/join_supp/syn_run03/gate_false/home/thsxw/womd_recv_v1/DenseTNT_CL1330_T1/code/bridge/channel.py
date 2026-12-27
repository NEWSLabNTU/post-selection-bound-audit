"""One preauthenticated, confidential, full-duplex pipe per role pair and seed.
Each endpoint owns a dedicated binary input and output. Closing output signals EOF.
No socket creation, credentials, endpoint selection, retries or logging here.
"""
import json, struct, hashlib
from .transfer import compact, need, pinned, SIZE, SEEDS

LIMIT = 8 * 1024 * 1024

def exact(f, size):
    body = bytearray()
    while len(body) < size:
        block = f.read(size-len(body))
        need(block and len(block) <= size-len(body))
        body.extend(block)
    return bytes(body)

def emit(f, data):
    view = memoryview(data)
    while view:
        n = f.write(view)
        need(type(n) is int and 0 < n <= len(view))
        view = view[n:]

class Channel:
    def __init__(self, endpoint, pair, seed, source):
        pinned(pair)
        need(seed in SEEDS and endpoint.authenticated_pair(pair, seed, source) is True)
        self.e = endpoint
        self.rx, self.tx = endpoint.incoming, endpoint.outgoing
        need(self.rx is not self.tx)
        self.ctx = ['CL1312', pair, seed]
        self.source = source
        self.h = hashlib.sha256()
        self.n = 0
        self.state = 'fresh'
        self.buf = bytearray()

    def send(self, kind, data, end=False):
        msg = compact([self.ctx, kind, data])
        signature = self.e.sign(msg)
        need(0 < len(msg) <= LIMIT and 0 < len(signature) <= 8192)
        emit(self.tx, struct.pack('>II', len(msg), len(signature)))
        emit(self.tx, msg)
        emit(self.tx, signature)
        self.tx.flush()
        if end:
            self.tx.close()

    def receive(self, kind, end=False):
        n, m = struct.unpack('>II', exact(self.rx, 8))
        need(0 < n <= LIMIT and 0 < m <= 8192)
        raw, sig = exact(self.rx, n), exact(self.rx, m)
        need(self.e.verify_peer(raw, sig) is True)
        obj = json.loads(raw)
        need(compact(obj) == raw and len(obj) == 3 and obj[:2] == [self.ctx, kind])
        if end:
            need(self.rx.read(1) == b'')
        return obj[2]

    def ready(self, header):
        need(self.state == 'fresh')
        if self.source:
            need(self.receive('ready') == header)
        else:
            self.send('ready', header)
        self.state = 'ready'

    def write(self, row):
        need(self.source and self.state == 'ready' and len(row) == 2933 and self.n + len(row) <= SIZE)
        self.buf.extend(row)
        self.h.update(row)
        self.n += len(row)
        if len(self.buf) >= 1024*1024:
            emit(self.tx, self.buf)
            self.buf.clear()
        return len(row)

    def payload_until_boundary(self):
        need(not self.source and self.state == 'ready')
        self.state = 'reading'
        while self.n < SIZE:
            block = exact(self.rx, min(SIZE-self.n, 1024*1024))
            self.h.update(block)
            self.n += len(block)
            yield block
        self.state = 'payload'

    def finish(self, footer):
        need(self.source and self.state == 'ready' and self.n == SIZE)
        need(footer['bytes'] == SIZE and self.h.hexdigest() == footer['stream_sha256'])
        if self.buf:
            emit(self.tx, self.buf)
            self.buf.clear()
        self.send('footer', footer, end=True)
        self.state = 'sent'
        return self.receive('ack', end=True)

    def footer(self, digest):
        need(not self.source and self.state == 'payload' and self.n == SIZE)
        obj = self.receive('footer', end=True)
        need(obj['stream_sha256'] == digest == self.h.hexdigest() and obj['bytes'] == SIZE)
        self.state = 'verified'
        return obj
