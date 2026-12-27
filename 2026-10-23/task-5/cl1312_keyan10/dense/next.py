"""Dormant C/D/E adapters, no grants or site I/O at import. Bind after independent review.
Neither the operator receipt nor the prior B3/B4 decision authorizes these stages."""
def need(ok):
    if not ok:raise ValueError('Dense hold')
def pair_contract(ds,source,dest,config,old_pairs):
    need(source['stage']=='B2-private-link' and dest['stage']=='table-consumer')
    need(source['host']=='118' and dest['host']=='241')
    need(config['model']=='DenseTNT' and config['scope'] in ('T1','E9'))
    for k in ('pair','closes','builds','main_builds','tables','refs',
              'reader_scope','configuration','max_table_bytes'):
        need(source[k]==dest[k])
    need(dest['reader_scope']==config['scope'] and dest['configuration']==ds.ident(config))
    need(dest['refs']==config['train_sha'] and dest['builds']==dest['main_builds'])
    keys=set(map(str,ds.SEEDS))
    for k in ('pair','tables','closes','builds'):
        need(set(dest[k])==keys)
    need(len(set(dest['pair'].values()))==3)
    need(set(old_pairs).isdisjoint(dest['pair'].values()) and len(set(old_pairs))==3)
    return ds.ident(source),ds.ident(dest)
def preconditions(ds,registry,proposal,decision):
    # B5 consumes only its own evidence attempt and does not switch source.
    return ds.b5(registry,proposal,decision)
def active(ds,reg,plan,cfg):
    # Approval of a proposed source is not activation. Distinct receipts are
    # externally authenticated over the same original chain, before table access.
    need(plan['configuration']==ds.ident(cfg) and cfg['scope']==plan['scope'])
    need(cfg['model']=='DenseTNT' and cfg['scope'] in ('E9','T1'))
    for k in ('B4','B5','ruling','activation'):
        ds.pinned(plan[k])
    need(len(set(plan[k] for k in ('B4','B5','ruling','activation')))==4)
    for field,k in [('active_release','activation'),('B5','B5'),('owner_source_ruling','ruling')]:
        need(reg.verify_bound_evidence(field,plan[k],plan) is True)
    need(reg.verify_original_release(ds.ident(plan),'reader-input',plan['attempt']) is True)
    return ds.ident(cfg)
def send_private(ds,registry,plan,observed,endpoints):
    # 118 only. The approved separate reader scope and specific paired release
    # must already be authenticated by stage admission. No access via B3.
    need(plan['reader_scope'] in ('T1','E9'))
    return ds.provide_tables(registry,plan,observed,endpoints)
def run_reader(ds,registry,plan,cfg,observed,table_plan,endpoints,scope_runtime,
               reader,paper,original,out,recipient):
    # 241 only. Select only the authorized consumer for the exact scope.
    pin=active(ds,registry,plan,cfg)
    need(pin==reader.identity(cfg) and table_plan['configuration']==pin)
    need(scope_runtime.scope==cfg['scope'] and plan['table_plan']==ds.ident(table_plan))
    need(scope_runtime.released(pin,cfg) is True)
    binding=ds.ReaderLink(registry,plan,cfg,reader.adapter,table_plan,observed,endpoints)
    # In-process attachment before main.execute. Scope runtime owns original
    # methods, reservation and acceptance; no proxy may change those semantics.
    need(scope_runtime.dense_binding is None)
    scope_runtime.dense_binding=binding
    j=original.k31(reader,paper,cfg,pin,scope_runtime,out,recipient)
    need(binding.tables==set(ds.SEEDS) and binding.used==set(ds.SEEDS))
    need(len(binding.private.order)==3 and tuple(binding.private.order)==tuple(ds.SEEDS))
    return j
