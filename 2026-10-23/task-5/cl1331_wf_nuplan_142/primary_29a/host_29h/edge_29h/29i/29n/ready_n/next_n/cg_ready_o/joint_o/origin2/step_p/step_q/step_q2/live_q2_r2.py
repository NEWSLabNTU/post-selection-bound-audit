"""Original-domain development CG only. No CLI, discovery, path inputs or issuer.

Use one verified module graph per isolated process. The original holder keeps
check_split credentials. Neither the fitting child nor its parent receives them.
The authenticated control and witness are different principals supplied by site.
"""
import io
import json
import os
from threading import Lock

import cg_single
import custody2
import guard131_q2
import holder_o
import junction_o
import native_dev_q
import origin_ready as ref
import source_batch
import transfer_o
from reader_ready import identity

need, canon, sha = ref.need, ref.canon, ref.digest
stamp = transfer_o.stamp
_IMAGE = None
_ROLE = Lock()
_ONCE = Lock()


def _install(role, software, runtime):
    """The independently pinned loader calls once after full measured load."""
    global _IMAGE
    need(_ROLE.acquire(False) and role in ('source', 'parent', 'child', 'holder')
         and stamp(software) and stamp(runtime), 'loaded role')
    _IMAGE = (role, software, runtime, os.getpid())


def _enter(role, runtime):
    need(_IMAGE is not None and _IMAGE == (role, _IMAGE[1], runtime, os.getpid())
         and _ONCE.acquire(False), 'role already consumed')
    return _IMAGE[1]


def source(*, original_code, review_bytes, batch, runtime, keeper, witness):
    """In the original source process only. Retain the one Batch here."""
    _enter('source', runtime)
    return source_batch.Batch(original_code=original_code, review_bytes=review_bytes,
                              batch=batch, runtime=runtime, keeper=keeper, witness=witness)


def parent(plan, seed, *, prepared, prior, accepted, original_code, review_bytes,
           channels, launch):
    """Optional pass-through for the existing independent supervisor. One member."""
    _enter('parent', plan.runtime)
    return junction_o.supervise(plan, seed, prepared=prepared, prior=prior, accepted=accepted,
                                original_code=original_code, review_bytes=review_bytes,
                                channels=channels, launch=launch)


def _peer(plan, seed, binding_bytes, proof, original_code, review_bytes):
    # Validate the historical pins and projection in memory, without any H5/group I/O.
    transfer_o.plan_bytes(plan)
    need(type(seed) is int and seed in ref.SEEDS, 'seed')
    t = plan.tickets[ref.SEEDS.index(seed)]
    b = custody2._projection(seed, binding_bytes, t, plan.runtime, proof)
    src = ref.references(original_code, review_bytes)[seed]
    c, y = b['common'], b['system']
    need(all(c[k] == v for k,v in src['shared']['common'].items())
         and all(y[k] == v for k,v in src['system'].items())
         and proof['basis'] == ref.basis(seed, src)
         and all(stamp(x) for x in (proof['keys'], proof['generation'], proof['receipt'],
                                     y['authorization'], y['reservation']))
         and src['historical_index'] not in (t.expected_sha256, y['authorization'], y['reservation']),
         'member originals')
    return t, b


def _request(address, entry, proof, binding, software):
    need(stamp(entry) and type(address) is bytes and stamp(software), 'transfer event')
    c, sy = binding['common'], binding['system']
    return canon(dict(address=json.loads(address), entry=entry, software=software,
        runtime=c['runtime'], owner=ref.DECISION, order=ref.ORDER, registration=ref.PLAN,
        program=ref.ENGINE, arm=ref.ARM, profile='BOUND_DEV', generation=proof['generation'],
        commitment=sha(canon(proof)), basis=proof['basis'], keys=proof['keys'],
        dev_store=c['dev_store'], group_map=c['group_map'], fields=holder_o.FIELDS,
        authorization=sy['authorization'], reservation=sy['reservation']))


def _file_id(values):
    need(type(values) in (tuple, list) and len(values)==5 and
         all(type(i) is int for i in values) and values[0]>=0 and min(values[1:3])>0,
         'descriptor identity')
    return tuple(values)


def _approval(raw, request):
    """Control's original projection. The identity must predate delivery."""
    need(type(raw) is bytes, 'control record')
    obj = json.loads(raw)
    gen = _file_id(obj['store'])
    need(stamp(obj['event']) and raw == canon(dict(request=sha(request), event=obj['event'],
         store=gen, current=True, exclusive=True, retained=True, prior_closed=True,
         single_use=True)), 'take approval')
    return obj['event'], gen


def _live(raw, event, stage):
    need(raw == canon(dict(event=event, stage=stage, current=True, exclusive=True))
         and type(raw) is bytes, 'inactive reservation')


def _gate(gate):
    need(type(gate) is dict and canon(gate)==canon(dict(split='dev', purpose='scoring',
         unlocked=True, registration_sha256=ref.PLAN)), 'development permission')


class _Serial:
    def __init__(self, first):
        self._pid = os.getpid()
        self._next = first
        self._lock = Lock()

    def _burn(self, stage):
        with self._lock:
            state, self._next = self._next, None
            need(os.getpid()==self._pid and stage==state, 'spent phase')

    def __reduce__(self):
        raise TypeError('local capability only')


class HolderDesk(_Serial):
    """Per released member, in the original holder, behind the protected service.

    control.granted(address,entry) returns the authenticated request and
    independent unlock pin, never a child-supplied pin. reserve() must atomically and durably
    consume the existing development right across all processes before delivery.
    """
    def __init__(self, *, control, store):
        need(_IMAGE is not None and _IMAGE[0]=='holder' and _IMAGE[3]==os.getpid(),
             'holder role')
        super().__init__('admit')
        self.control, self.store = control, store

    def admit(self, request):
        self._burn('admit')
        need(type(request) is bytes, 'request')
        r = json.loads(request)
        a = r['address']
        need(request == canon(r) and type(a['pid']) is int and a['pid']>0 and
             type(a['seed']) is int and a['seed'] in ref.SEEDS and stamp(r['entry'])
             and r['software']==_IMAGE[1] and r['runtime']==_IMAGE[2]
             and (r['owner'],r['order'],r['registration'],r['program'],r['arm'],r['profile'])==
             (ref.DECISION,ref.ORDER,ref.PLAN,ref.ENGINE,ref.ARM,'BOUND_DEV')
             and canon(r['fields'])==canon(holder_o.FIELDS), 'holder scope')
        granted, unlock_pin = self.control.granted(canon(a), r['entry'])
        need(type(granted) is bytes and granted==request and stamp(unlock_pin),
             'independent release')
        data = self.control.unlock(r['entry'])
        need(type(data) is bytes and sha(data)==unlock_pin, 'unlock identity')
        def unique(items):
            obj = dict(items)
            need(len(obj)==len(items), 'ambiguous unlock')
            return obj
        unlock = json.loads(data.decode('utf-8'), object_pairs_hook=unique)
        need(type(unlock) is dict and type(unlock.get('seed')) is int
             and unlock['seed']==a['seed'] and unlock.get('draft') is False
             and unlock.get('registration_sha256')==ref.PLAN, 'original registration')
        gate = guard131_q2.check_split('dev', 'scoring', unlock)
        _gate(gate)
        raw = self.control.reserve(request)
        self.event, self.generation = _approval(raw, request)
        self.map_pin = r['group_map']
        self._next = 'acquire'
        return gate, raw

    def _current(self, event, stage):
        self._burn(stage)
        need(event==self.event, 'different reservation')
        _live(self.control.current(event, stage), event, stage)

    def acquire(self, event):
        self._current(event, 'acquire')
        stream = self.store.take_once(event)
        try:
            need(identity(stream)==self.generation, 'wrong store generation')
        except BaseException:
            stream.close()
            raise
        self._next = 'groups'
        return stream

    def groups(self, event):
        self._current(event, 'groups')
        # The holder must verify the actual hash/rewind witness before releasing the buffer.
        need(self.control.whole_file_witnessed(event) is True, 'whole file pending')
        raw = self.store.original_groups(event)
        need(type(raw) is bytes and sha(raw)==self.map_pin, 'wrong original group bytes')
        return raw


class _Original(_Serial):
    """Child-side projection only. No credential, path, writer, retry or second reader."""
    def __init__(self, address, binding, proof, software, provider, witness):
        super().__init__('endpoint')
        need(provider is not witness, 'independent observation')
        self.address, self.binding, self.proof = address, binding, proof
        self.software, self.provider, self.witness = software, provider, witness

    def attach(self, endpoint):
        def claim(address, entry):
            self._burn('endpoint')
            need(type(address) is bytes and address==self.address and stamp(entry), 'delivery identity')
            self.request = _request(address, entry, self.proof, self.binding, self.software)
            pair = endpoint(address, entry)
            self._next = 'admit'
            return pair
        return claim

    def admit(self, scope, registration_sha256, fields):
        self._burn('admit')
        dest = json.loads(self.address)
        need(registration_sha256==ref.PLAN and fields is holder_o.FIELDS and
             canon(scope)==canon(dict(seed=dest['seed'], binding_sha256=dest['binding_sha256'],
                                     generation=self.proof['generation'])), 'admission scope')
        gate, record = self.provider.admit(self.request)
        _gate(gate)
        self.event, self.generation = _approval(record, self.request)
        # Lookup by the original entry only. No observed results sent as expectations.
        independent = self.witness.reserved(json.loads(self.request)['entry'])
        need(type(independent) is bytes and independent==record, 'independent reservation')
        self._next = 'acquire'
        return gate

    def acquire(self):
        self._burn('acquire')
        raw = self.provider.acquire(self.event)
        try:
            need(type(raw) is io.FileIO or (type(raw) is io.BufferedReader and
                 type(raw.raw) is io.FileIO), 'original descriptor')
            self.fd = raw.fileno()
            need(identity(raw)==self.generation and raw.tell()==0 and
                 os.lseek(self.fd,0,os.SEEK_CUR)==0 and
                 self.witness.delivered(self.event,self.fd,self.generation) is True,
                 'delivered file')
        except BaseException:
            raw.close()
            raise
        self.stream = raw
        self._next = 'groups'
        return raw

    def groups(self):
        self._burn('groups')
        need(self.stream.fileno()==self.fd and self.stream.tell()==0 and
             identity(self.stream)==self.generation, 'changed before group handover')
        raw = self.provider.groups(self.event)
        need(type(raw) is bytes and sha(raw)==self.binding['common']['group_map'] and
             identity(self.stream)==self.generation and self.stream.fileno()==self.fd and
             self.witness.paired(self.event, self.fd, raw) is True, 'unmatched group handover')
        return raw


def member(plan, seed, *, binding_bytes, proof, original_code, review_bytes, endpoint,
           provider, witness):
    """For an original loader that already owns junction_o.worker. Do not call worker twice."""
    software = _enter('child', plan.runtime)
    t, b = _peer(plan, seed, binding_bytes, proof, original_code, review_bytes)
    address = transfer_o.target(plan, seed, os.getpid(), binding_bytes)
    original = _Original(address, b, json.loads(canon(proof)), software, provider, witness)
    dev = native_dev_q.Development(original, seed=seed, expected_sha256=t.expected_sha256,
                                   binding_bytes=binding_bytes, proof=proof)
    return dev, original.attach(endpoint)


def worker(plan, seed, *, binding_bytes, proof, channels, original_code, review_bytes,
           endpoint, authority, journal, provider, witness):
    """The original isolated child's only execution. Exit is still owned by joint_o."""
    try:
        dev, paired = member(plan, seed, binding_bytes=binding_bytes, proof=proof,
              original_code=original_code, review_bytes=review_bytes, endpoint=endpoint,
              provider=provider, witness=witness)
        return junction_o.worker(plan, seed, binding_bytes=binding_bytes, proof=proof,
              channels=channels, engine=cg_single, original_code=original_code,
              review_bytes=review_bytes, endpoint=paired, authority=authority,
              dev=dev, journal=journal)
    except BaseException:
        raise SystemExit(1) from None
