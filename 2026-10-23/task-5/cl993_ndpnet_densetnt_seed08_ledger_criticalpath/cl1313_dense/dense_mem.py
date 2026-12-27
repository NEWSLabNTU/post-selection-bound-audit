"""A only. Same original authenticated administration pipes, no direct network connector."""
from contextlib import contextmanager
from pathlib import Path
import sealed,relay
from profile13 import A,I,PROFILE,LIMITS,ROUTE,SEALED,RELAY,SEEDS,spec,valid
from bridge.transfer import need,sha,SIZE
from bridge.reader import ident
class DenseRoutes:
    def __init__(self,plan,admin):
        need(sha(Path(sealed.__file__).read_bytes())==SEALED and sha(Path(relay.__file__).read_bytes())==RELAY)
        need(isinstance(admin.admin,relay.Stream))
        self.plan,self.admin=plan,admin
        self.seen=set()
        self.keys=set()

    @contextmanager
    def open_once(self,pin,role,seed,pair):
        p=self.plan
        need(ident(p)==pin and role==p['stage'] and role in (A,I))
        need(seed==SEEDS[len(self.seen)] and pair==p['pair'][str(seed)] and pair not in self.seen)
        self.seen.add(pair)
        need(p['route']==ROUTE and p['per_seed']==SIZE and p['total']==3*SIZE and p['limits']==list(LIMITS))
        x=spec(pair,seed,p['io_timeout'])
        offer=sealed.Offer(x,role==A)
        peer=self.admin.exchange_public_offer(pin,role,seed,offer.public)
        valid(peer,I if role==A else A,x)
        for item in (offer.public,peer):
            for j in (0,64):
                key=item['keys'][j:j+64]
                need(key not in self.keys)
                self.keys.add(key)
        ep=offer.open_once(peer,self.admin.admin)
        need(self.admin.confirm_channel(pin,role,seed,ep.channel) is True)
        yield ep
        hashes=ep.finish()
        need(self.admin.confirm_closed(pin,role,seed,ep.channel,hashes) is True)
