"""29G. Pure resource arithmetic, with the original 29D module supplied locally.

Only aggregate, already reconciled amounts, in bytes. No service or grant API.
A scope is an opaque name for ONE version/batch/generation and accounting cut.
Pool IDs identify physical budgets, not processes. Operator IDs are role labels,
not proof of identity. "free" is the effective headroom AFTER base at this cut.
"""
import budget29d_py39 as old

STAGES = old.STAGES
USES = old.KINDS
DAYS = ('D0', 'D1', 'D2')
N = old.natural


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def tag(x):
    need(type(x) is str and x and x == x.strip(), 'identifier')
    return x


def fields(x, names, label):
    if x is None:
        return {}
    need(type(x) is dict and set(x).issubset(names), label)
    return x


def writer(shape, host):
    """Use original simultaneous terms. Resolve even partially supplied dimensions."""
    dims = {}
    for key, names, prefix, least in [('lengths', USES, 'B_', 1), ('days', DAYS, '', 0)]:
        for name, n in fields(host.get(key), names, key).items():
            if n is not None:
                dims[prefix+name] = N(n, key, least)
    model = old.profile(shape, ptr=host.get('ptr'))
    unit = host.get('unit')
    if unit is not None:
        N(unit, 'unit', 1)
    result = {}
    files = {'attempt': 64}
    absent = []
    for stage in STAGES:
        section = model['stages'][stage]
        symbols = section['symbols']
        ram = section['known'] + sum(k*dims[u] for u,k in symbols.items() if u in dims)
        if stage in USES:
            name = 'B_'+stage
            if name not in dims:
                absent.append(name)
            else:
                files[stage+'.body'] = dims[name]
                files[stage+'.commit'] = old.marker_length(stage, dims[name])
        # The original write-once files persist after each purpose's buffers die.
        allocated = None if unit is None else sum(((n+unit-1)//unit)*unit for n in files.values())
        result[stage] = dict(ram=ram, symbols={u:k for u,k in symbols.items() if u not in dims},
                             disk=allocated, logical=sum(files.values()), files=len(files),
                             disk_missing=absent.copy()+(['unit'] if unit is None else []))
    return result


def array_row(shape, entry):
    """Range in the original flattened seed-action order, [first,first+count)."""
    part = entry['kind']
    need(part in ('tp','p7'), 'array kind')
    start = N(entry['first'], 'first')
    count = N(entry['count'], 'count', 1)
    total = old.SEEDS*shape.actions
    need(start + count <= total, 'array extent')
    sizes = old.capture(shape)['items']
    n = sizes['trajectory']+sizes['probability'] if part == 'tp' else sizes['metrics']
    return (part, start, start+count, (n//total)*count)


def balance(shape, pool, host_ram, reuse, scope):
    """No credit derived from another pool or from equal byte counts alone."""
    base, free = pool.get('base'), pool.get('free')
    gaps = [key for key in ('base','free','charged','promises') if pool.get(key) is None]
    if base is not None:
        N(base,'base')
    if free is not None:
        N(free,'free')
    charged = pool.get('charged')
    promises = pool.get('promises')
    for table in (charged, promises, reuse):
        need(table is None or type(table) is list, 'rows')
    paid, arrays, spans = {}, {}, []
    for e in charged or ():
        src = tag(e['source'])
        need(src not in paid and src != scope, 'duplicate base source')
        if e['kind']=='other':
            paid[src] = N(e['bytes'], 'paid')
        else:
            need(host_ram, 'wrong array pool')
            part, i, j, n = arrays[src] = array_row(shape,e)
            need(all(t!=part or b<=i or a>=j for t,a,b in spans), 'overlap')
            spans.append((part,i,j))
            paid[src] = n
    if base is not None:
        need(sum(paid.values())<=base, 'base exceeded')

    offset = 0
    if host_ram:
        if reuse is None:
            gaps.append('reuse')
        if charged is not None and reuse is not None:
            used = set()
            for entry in reuse:
                src = tag(entry['source'])
                need(src not in used, 'duplicate reuse')
                need(arrays.get(src)==array_row(shape,entry), 'not same array')
                used.add(src)
                if base is not None:
                    offset += paid[src]
            need(used==set(arrays), 'unmatched resident array')

    due = dict.fromkeys(STAGES,0)
    seen = set()
    for row in promises or ():
        src = tag(row['source'])
        need(src!=scope and src not in arrays and src not in seen, 'duplicate demand')
        seen.add(src)
        cap = N(row['total'],'promise')
        reflected = paid.get(src,0) if base is not None else 0
        need(paid.get(src,0)<=cap,'promise exceeded')
        if 'during' in row:
            phases = row['during']
            need(type(phases) is list and phases and len(phases)==len(set(phases))
                 and set(phases)<=set(STAGES) and row.get('timing_scope')==scope, 'timing')
        else:
            phases = STAGES
        for stage in phases:
            due[stage] += cap-reflected
    return base,free,offset,due,gaps


def charge(table, stage, label, gaps):
    x = table.get(stage)
    if x is None:
        gaps.append(label)
        return None
    if type(x) is dict:
        need(set(x)=={'lower'},'bound')
        gaps.append(label+'.lower_only')
        x=x['lower']
    return N(x,label)


def estimate(scope, shape, *, host=None, reader=None):
    """Return numeric scenarios and open items. Never infer a service or start right.

    host: scope, operator, ram, disk, pools, reuse, ptr, unit, lengths, days,
          workspace (temporary RAM), ram_extra (other residuals), disk_extra.
    reader: scope, operator, ram, disk, pools (only separate pools), ram_extra,
            disk_extra. Both extras exclude already priced or resident bytes.
    Each series is keyed by 29D stage. Explicit zero means evidenced zero.
    """
    tag(scope)
    roles = {}
    providers, resource, gaps = {}, {}, []
    for role, packet in (('host',host),('reader',reader)):
        if packet is None or packet.get('scope') is None or packet.get('operator') is None:
            gaps.append(role+'.binding')
            roles[role]={}
            continue
        need(packet['scope']==scope,'snapshot')
        tag(packet['operator'])
        roles[role]=packet
        for key in ('ram','disk'):
            if packet.get(key) is None:
                gaps.append(role+'.'+key)
                continue
            name = tag(packet[key])
            need(resource.setdefault(name,key)==key, 'mixed pool')
        for name,pool in packet.get('pools',{}).items():
            need(name in (packet.get('ram'),packet.get('disk')), 'foreign pool')
            need(name not in providers, 'duplicate pool')
            need(role=='host' or name not in (roles['host'].get('ram'),roles['host'].get('disk')),
                 'host pool owner')
            providers[name]=pool
        for key in ('ram_extra','disk_extra','workspace'):
            if key=='workspace' and role=='reader':
                need(key not in packet, 'reader workspace belongs in ram_extra')
            fields(packet.get(key),STAGES,'stage')
    h,r = roles['host'],roles['reader']
    if h and r:
        need(h['operator']!=r['operator'],'same operator')
    chargeable=writer(shape,h)
    results={}
    missing=set(gaps)
    for name,kind in resource.items():
        pool=providers.get(name,{})
        own=h.get(kind)==name
        shares=r.get(kind)==name
        main_ram=own and kind=='ram'
        base,free,credit,due,unresolved=balance(shape,pool,main_ram,
                                              h.get('reuse') if main_ram else None,scope)
        timeline={}
        for stage,src in chargeable.items():
            gap=unresolved.copy()
            gross=0
            if own:
                gross=src[kind]
                gap.extend(src['symbols'] if main_ram else src['disk_missing'])
            pieces={}
            for label,packet,active in (('host',h,own),('reader',r,shares)):
                if active:
                    key=kind+'_extra'
                    pieces[label]=charge(packet.get(key) or {},stage,label+'.'+key,gap)
            if main_ram:
                pieces['workspace']=charge(h.get('workspace') or {},stage,'workspace',gap)
            subtotal=(gross or 0)-credit+sum(x for x in pieces.values() if x is not None)+due[stage]
            timeline[stage]=dict(original=gross,credit=credit,new_listed=None if gross is None else gross-credit,
                                 extra=pieces,pending=due[stage],subtotal=subtotal,
                                 with_base=None if base is None else base+subtotal,missing=gap)
            missing.update(name+'.'+stage+'.'+key for key in gap)
        peak_stage=max(STAGES,key=lambda s:timeline[s]['subtotal'])
        most=timeline[peak_stage]['subtotal']
        complete=not gaps and all(not e['missing'] for e in timeline.values())
        results[name]=dict(kind=kind,base=base,free=free,stages=timeline,
                           largest_subtotal=most,subtotal_stage=peak_stage,
                           peak_added=most if complete else None,
                           peak_with_base=base+most if complete else None,
                           margin=free-most if complete else None)
    # No scalar "machine peak" can add unrelated RAM and volume budgets.
    return dict(writer=chargeable,pools=results,missing=sorted(missing),issuance='NOT_ISSUED')
