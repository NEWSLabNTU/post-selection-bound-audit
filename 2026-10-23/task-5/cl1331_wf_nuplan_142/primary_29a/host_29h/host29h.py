"""P09 29H. Only an in-process adapter. No CLI, authority acquisition or receipt reader.

The authenticated host supplies the original binding, independently observed
deployment and services. No new issue, path resolution service or recovery call.
"""
from dataclasses import dataclass
from threading import Lock
from types import SimpleNamespace as NS

import connect29
import resource29g
import service_link as service
from writer29d_py39 import LengthMeter


HOST = 'a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38'
P7 = '5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499'


class Stop(RuntimeError):
    pass


def need(ok, why):
    if not ok:
        raise Stop(why)


@dataclass(frozen=True)
class Assignment:
    # Value object projected by the trusted issuer, never a grant by itself.
    binding: service.Binding
    directory: str
    cut: str
    shape: resource29g.old.Shape


def preflight(order, observed, scope, versions, site, reader, installed, host_budget, read_budget):
    """Pure checks before occupation. 'installed' comes from the authenticated
    loader as {role: (actual module object, verified source digest)}.
    """
    a=order.binding
    need(type(a) is service.Binding and type(observed) is service.Binding and a==observed,
         'binding')
    need((a.domain,a.batch,a.generation,a.package,a.keys,a.day)==(
        service.DOMAIN,scope.batch,scope.generation,scope.package_sha,scope.key_sha,scope.day_sha),
        'generation')
    need(a.software==service.version_pairs(versions) and
         tuple(k for k,_ in a.systems)==service.SYSTEMS and
         tuple(k for k,_ in a.external)==service.EXTERNAL and all(
             type(x) is str and x for _,x in a.external),'deployment')
    need(a.writer_id and a.reader_id and a.writer_id!=a.reader_id and
         site.identity==a.writer_id and reader.identity==a.reader_id and
         callable(reader.lookup),'principals')
    for key,digest in (('host',HOST),('p7',P7)):
        module,actual=installed[key]
        need(module is getattr(site,key) and actual==digest,'loaded '+key)
    need(callable(site.host.Host) and callable(site.p7.P7) and callable(site.enter),'host')
    need(host_budget and read_budget and host_budget.get('operator')==a.writer_id and
         read_budget.get('operator')==a.reader_id,'budget roles')
    need(order.shape.windows==len(scope.roster),'window count')
    bill=resource29g.estimate(order.cut,order.shape,host=host_budget,reader=read_budget)
    need(not bill['missing'] and bill['pools'] and all(
        p['margin'] is not None and p['margin']>=0 for p in bill['pools'].values()),'budget')
    # These are pre-authorized upper bounds. No first encode for sizing.
    return bill, {k:host_budget['lengths'][k] for k in service.PURPOSES}


class Host241:
    """One call for one assigned generation. State is administrative only.

    The caller owns the stable unique directory, current(order,stage,bill),
    and site.enter(scope) -> {binding, valid(binding,stage), release()}.
    The original file29 attempt remains consumed independently of this object.
    """
    def __init__(self):
        self._once=Lock()
        self.state='NEW'
        self.last_write=None
        self.create_returned=False
        self.lengths=None

    def use(self, lib,scope,packs,day,versions,observed,site,emit,*,
            order,current,installed,reader,host_budget,read_budget):
        """Private return unchanged. The reader receives ONLY Binding and purpose."""
        need(self._once.acquire(blocking=False),'spent')
        self.state='CHECKING'
        try:
            bill,limits=preflight(order,observed,scope,versions,site,reader,installed,
                                   host_budget,read_budget)
            a=order.binding
            need(callable(current) and current(order,'before_attempt',bill) is True,'authority')
            need(tuple(packs)==service.SYSTEMS and tuple(
                (packs[s]['system'],packs[s]['ledger_sha']) for s in service.SYSTEMS)==a.systems,
                'members')
            # Counts only, on the in-memory packages. No extra stream or scoring.
            for s in service.SYSTEMS:
                windows=packs[s]['windows']
                need(len(windows)==order.shape.windows and
                     sum(len(w['actions']) for w in windows)==order.shape.actions and
                     sum(max(0,len(w['actions'])-32) for w in windows)==order.shape.replacements,
                     'action budget')

            def enter(sc):
                need(sc is scope and self.state=='ENTERING' and
                     current(order,'enter',bill) is True,'occupation')
                self.state='OCCUPIED'
                original=site.enter(sc)
                owner=self

                class Lease:
                    @property
                    def binding(self):
                        return original.binding

                    def valid(self,signed,stage):
                        # read.K is reached only after Writer.create returned.
                        if stage.startswith('read.'):
                            need(owner.last_write==stage[5:],'pending purpose')
                            owner.create_returned=True
                        if (original.binding!=a or signed!=a or
                                current(order,stage,bill) is not True or
                                original.valid(signed,stage) is not True):
                            return False
                        if stage.startswith('write.'):
                            owner.last_write=stage[6:]
                            owner.create_returned=False
                        # Only connect29 handles confirmed.K from the original
                        # parent after it has compared both reference and body.
                        return True

                    def release(self):
                        original.release()
                return Lease()

            def encode(kind,value):
                raw=site.encode(kind,value)
                need(type(raw) is bytes and 0<len(raw)<=limits[kind],'encoded budget')
                return raw

            # Keep the day roster in site.inputs separate from scope.roster.
            bound=NS(enter=enter,encode=encode,**{k:getattr(site,k) for k in (
                'inputs','host','p7','ret','means','open_new','open_means',
                'check_saved','predictions','scale')})
            meter=LengthMeter()
            self.state='ENTERING'
            result=meter.run(connect29,service,lib,scope,packs,day,versions,observed,bound,emit,
                             authority=a,directory=order.directory,writer_id=site.identity,
                             reader=reader)
            self.lengths=meter.lengths()
            self.state='RETURNED'
            return result
        except BaseException:
            # No cleanup, reread, guessed success, resend, or use of a second location.
            self.state=('HOLD_AFTER_CREATE' if self.create_returned else
                        'HOLD_WRITE_UNKNOWN' if self.last_write is not None else
                        'HOLD_BEFORE_WRITE')
            raise
