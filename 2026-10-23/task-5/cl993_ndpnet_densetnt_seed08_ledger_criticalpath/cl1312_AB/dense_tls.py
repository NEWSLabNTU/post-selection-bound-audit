"""CL1312 A. Reuse direct_tls.Offer and its Endpoint directly. No independent framing."""
from contextlib import contextmanager
from pathlib import Path
from bridge.channel import LIMIT
from bridge.transfer import SEEDS, SIZE, need, pinned, sha
from bridge.reader import ident
from registry_ab import A,I

PROFILE='DenseTNT-CL1312-A-R9-118-241'
LINK='2e6b5aae0dc472572e73fb8428c9aecf93594f17e4b0ce959764201315151f44'
ADDRESSES=('10.2.15.118','10.4.42.241')
# Channel signs one footer downstream and the ready plus ack upstream.
# Source=True -> outgoing[0], incoming[1]. The reverse messages are fixed hash records.
LIMITS=(SIZE+8+LIMIT+8192,2*(8+1024+8192))

class DenseRoutes:
    def __init__(self,plan,admin):
        import direct_tls
        need(sha(Path(direct_tls.__file__).read_bytes())==LINK)
        self.link,self.plan,self.admin=direct_tls,plan,admin
        self.seen=set()
        self.keys=set()

    @contextmanager
    def open_once(self,pin,role,seed,pair):
        p=self.plan
        need(ident(p)==pin and role==p['stage'] and role in (A,I))
        need(seed==SEEDS[len(self.seen)] and pair==p['pair'][str(seed)] and pair not in self.seen)
        self.seen.add(pair)
        pinned(pair)
        port=p['ports'][str(seed)]
        need(p['tls_profile']==PROFILE and p['per_seed']==SIZE and p['total']==3*SIZE)
        need(p['link_sha']==LINK and p['limits']==list(LIMITS))
        offer=self.link.Offer(source=role==A,addresses=ADDRESSES,port=port,pair=pair,
                              seed=seed,limits=LIMITS,seconds=p['io_timeout'])
        peer=self.admin.exchange_public_offer(pin,role,seed,offer.public)
        need(peer['spec']==offer.spec and peer['source'] is (role==I))
        for item in (offer.public,peer):
            key=sha(bytes.fromhex(item['der']))
            need(key not in self.keys)
            self.keys.add(key)
        ordered=[offer.public,peer] if role==A else [peer,offer.public]
        channel=sha(self.link.wire(ordered))
        def listening(value):
            need(role==I and value==channel)
            need(self.admin.confirm_listening(pin,role,seed,channel) is True)
        if role==A:
            need(self.admin.wait_for_listener(pin,role,seed,channel) is True)
        ep=offer.connect_once(peer,listening)
        try:
            need(ep.channel==channel)
            yield ep
            ep.finish()
            need(self.admin.confirm_closed(pin,role,seed,channel) is True)
        finally:
            ep.sock.close()
