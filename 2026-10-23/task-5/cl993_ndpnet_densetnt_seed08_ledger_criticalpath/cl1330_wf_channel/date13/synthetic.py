"""PC synthetic only. No host, SSH, real grants, data or persistent key material."""
import sys, time, hashlib, json, types, ssl
from pathlib import Path
from types import SimpleNamespace as NS
from collections import defaultdict
from contextlib import contextmanager
P=Path(__file__).resolve().parent
T=P.parents[2]
sys.path.insert(0,str(P.parent))
from date13 import relay as r,dates
from date13.relay import sha,need
A=T/'cl1330_keyan10/wf/approval22'
D=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/a13_pc'


def read(p,h):
    b=p.read_bytes()
    need(sha(b)==h)
    return b


def mod(p,h):
    x=types.ModuleType(p.stem)
    x.__file__=str(p)
    exec(compile(read(p,h),str(p),'exec'),vars(x))
    return x


c=mod(A/'service_pc01/custody.py','78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932')
src=mod(D/'source13.py','c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad')
fixture=mod(D/'fixture13_r2.py','57503f32f10e39892a485f2c10b062c5ae41e5708f5d6136dc9666122e1c00ca')
recipe=mod(A/'roster22.py','8be0c79fdf8e66d35a147eb287b92dbbf124620e9b465f7fa725b191908e5cb8')
js=read(T/'cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py',
    'fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1')
blocks=fixture.extract(js,{'connected_blocks'},dict(defaultdict=defaultdict)).connected_blocks
rows,days=fixture.build()
roster=dict(list_sha256=src.LIST,verified_mapping_sha256=src.MAP,recordings=recipe._map(rows))
expected=json.loads(read(D/'SYNTHETIC_DAYS.json','87bd24c008bf4b721c254bebec69c6b96fb60942fb2f8ab1e144bba6b77b7a37'))
tr=('vehicle_day,city\n'+''.join(days[20+i%44]+'_veh-'+str(500+i)+',other-city\n' for i in range(564))).encode()
src.TRAIN=sha(tr)  # in-memory test-only module
flags=[dict(day=[v['city'],k],date_seen_dev=v['date_seen_dev']) for k,v in expected.items()]
ex=src.encode(dict(schema='cl999e-ho7b-exposure-v1',exclusion_list='m0',daily_flags=flags,inputs=dict(
    list_sha256=src.LIST,dev_registry_sha256=src.DEV,training_pool_registry_sha256=src.TRAIN,assembler_sha256=src.ASSEMBLER))).ljust(69812)
src.EXPOSURE=sha(ex)
p=lambda s:sha(s.encode())


def reject(label,fn):
    try:fn()
    except ValueError:
        print('REJECT',label)
        return
    raise AssertionError(label)


def trial(fault):
    touched=[]
    svc=NS()
    receiver=dates.Receiver(svc,src)
    common=dict(domain=r.DOMAIN,account='thsxw',truth_join=False,attempt=1,sender=243,receiver=241,
        expires_ns=time.time_ns()+60*10**9,source_sha256=src.TRAIN,source_path=c.TRAIN_PATH,
        item13_sha256=p('item'),pair_sha256=p('test'+fault),permit243_sha256=p('243'),
        permit241_sha256=p('241'),public_sha256=sha(receiver.public),roster_sha256=sha(src.encode(roster)))
    a,b=NS(host=243,**common),NS(host=241,**common)
    proof=NS(source_sha256=src.TRAIN,item13_sha256=a.item13_sha256,wire_bytes=r.SIZE)
    def record(g,tag,h,wh):
        if g is not a or h!=sha(src.encode(dict(source_sha256=src.TRAIN,recordings=564,dates=days[20:64]))):
            raise AssertionError('independent synthetic projection mismatch')
        proof.binding,proof.projection_sha256,proof.wire_sha256=tag,h,wh
        return True
    def send(g,body):
        need(g is a and sha(body)==proof.wire_sha256 and len(body)==r.SIZE)
        need(all(x not in body for x in (b'veh-',b'other-city',b'2100.',b'dates',b'source_sha256')))
        touched.append('emitted')
        box.append(body)
        return True
    def take(g):
        touched.append('registry')
        return tr
    box=[]
    sender=dates.Sender(NS(verified_grant_for_this_process=lambda:a,authenticated_public=lambda g:receiver.public,
        verified_openssl=lambda g:'/usr/bin/openssl',take_registry_once=take,commit_source_proof=record,
        emit_ciphertext_once=send),src)
    if fault=='public':a.public_sha256=p('unbound')
    if fault=='expired':a.expires_ns=1
    if fault=='direction':a.receiver=142
    if fault=='truth':a.truth_join=True
    if fault=='reused_permit':a.permit241_sha256=a.permit243_sha256
    try:h=c.DateSide(sender,src).export243()
    except ValueError:
        need(not touched)
        raise
    need(touched==['registry','emitted'] and h==proof.projection_sha256)
    if fault=='repeat_sender':
        sender.send_verified_dates(a,src.encode(dict(source_sha256=src.TRAIN,recordings=564,dates=days[20:64])),h)
        raise AssertionError('unexpected sender reuse')
    if fault=='wrong_proof':proof.projection_sha256=p('different')
    if fault=='wrong_pair':b.pair_sha256=p('other')
    if fault=='short':box[0]=box[0][:-1]
    if fault=='damage':box[0]=box[0][:-1]+bytes([box[0][-1]^1])
    if fault=='mac':
        z=box[0]
        box[0]=z[:-50]+bytes([z[-50]^1])+z[-49:]
        proof.wire_sha256=sha(box[0]) # both fixture hashes updated, still wrong MAC
    svc.verified_grant_for_this_process=lambda:b
    svc.authenticated_projection=lambda g:proof
    svc.take_ciphertext_once=lambda g,q,n:incoming.pop()
    def commit(g,pr,nodes,status):
        need(g is b and pr is proof and nodes==expected and status['sizes']==[150,92,1])
        touched.append('private')
        return fault!='seal'
    svc.commit_private=commit
    incoming=[]
    def deliver(packet,deadline):
        incoming.append(packet)
        result=c.DateSide(receiver,src).seal241(roster,ex,blocks)
        need(result==sha(src.encode(expected)))
        return True
    def done(host):
        return NS(binding=r.binding(a),host=host,wire_sha256=proof.wire_sha256,wire_bytes=r.SIZE,
                  rc=int(host==241 and fault=='exit'),eof=fault!='eof',no_stop=True,exit_sha256=p(str(host)+'exit'))
    @contextmanager
    def consume(domain):
        need(domain==r.DOMAIN and 'spent' not in touched)
        touched.append('spent')
        yield NS(grant=a,take_ciphertext_once=lambda n,t:box.pop(),deliver_ciphertext_once=deliver,
                 verified_exit=done,commit_and_readback=lambda *x:fault!='receipt')
    pc=NS(consume_once=consume)
    result=r.forward_once(pc)
    if fault=='repeat_receiver':receiver.receive_verified_dates_once(b,proof)
    if fault=='repeat_relay':r.forward_once(pc)
    if fault or result!=r.binding(b) or touched!=['registry','emitted','spent','private'] or box or incoming:
        raise AssertionError('unexpected completion '+fault)
    print('PASS 564 fictional rows, 44 dates, 243 nodes matching, blocks 150/92/1, wire',r.SIZE)
    if len({src.TRAIN,h,proof.wire_sha256,sha(src.encode(expected))})!=4:
        raise AssertionError('digest domains')
    print('PASS source, transport and sealed day-map digests distinct')


if __name__=='__main__':
    import cryptography
    print('PC only',ssl.OPENSSL_VERSION,cryptography.__version__)
    trial('')
    for x in ('public','expired','direction','truth','reused_permit','wrong_proof','wrong_pair','short','damage',
              'mac','seal','exit','eof','receipt','repeat_sender','repeat_receiver','repeat_relay'):
        reject(x,lambda:trial(x))
    print('No site, operational grants, real data, sockets, authenticated services or SSH used.')
