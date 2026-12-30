"""In-process, original private custodian only. No CLI or credentials.
The original lock, authentic role attestations, read-only deployment, one-use
debit and source authority must precede the corresponding operation. Never
serialize buffers, control objects, witness, fields, errors or handles."""
def need(v,k):
    if not v:raise ValueError(k)

def evidence(N,H,J,*,ref_blob,landing_blob,landing_pin,reference,locks,
             listed,parents,epoch):
    """N=pair_n2, H=first_use, J=join2. Sole metadata pass before member reads.
    Use independently authenticated listed, locks and held directories.
    Preserve ref_blob, landing_blob and the held chain for the original lease.
    """
    need(set(parents)==set(J.ROLES)==set(listed['files'])==set(listed['proofs'])
         and len(J.ROLES)==9,'coverage')
    need(listed['epoch']==epoch,'epoch')
    paired=N.pair(ref_blob,landing_blob,landing_pin,reference)
    return H.project(J,paired=paired,reference=reference,landing_pin=landing_pin,
        locks=locks,listed=listed,epoch=epoch,
        metadata=lambda role,path:H.held_stat(parents,role,path))

def current(H,J,M,K,*,g,witness,terms,trust,last_check_ns,grant_bytes,grant_cap):
    epoch=trust[2]
    need(g['epoch']==witness['epoch']==epoch,'epoch')
    need(g['observer']==witness['observer'],'observer')
    H.compare(J,g,witness,terms,epoch,last_check_ns)
    M.scope(J,g,witness,terms,epoch,last_check_ns,grant_bytes)
    K.terms_ok(J,trust,grant_bytes,epoch,grant_cap)

def presign(Q,Y,M,A,U,P,K,*,folder,side_receipt,client_bytes,parent_bytes,
            trust,bill,loader,original_sizes):
    """Only in the independently authenticated review context, after current.
    No candidate supplied. Return review fields, never a signature."""
    _,A4,C4=Q.connect(Y,M,A,folder=folder,side_receipt=side_receipt,
        client_bytes=client_bytes,parent_bytes=parent_bytes,trust=trust)
    return U.independent(P,K,C4,A4,bill=bill,loader=loader,
        original_sizes=original_sizes,trust=trust)

def match(Q,Y,M,A,U,P,K,J,*,folder,side_receipt,client_bytes,parent_bytes,
          trust,bill,loader,pair,g,witness,terms,last_check_ns,grant_bytes,
          grant_cap,reviewed):
    """Custodian only after separate signature verification and current.
    reviewed must be authenticated externally, never this holder's own output."""
    fields,issuer_pin,caps=reviewed
    names=K.slots(bill)
    need(len(fields)==5 and set(fields)==set(names.values())==set(caps),'slots')
    need(all(type(caps[k]) is int and caps[k]==fields[k][1] for k in fields),'length')
    need(issuer_pin==fields[names['issuer_n.py']][0],'issuer')
    _,_,C4=Q.connect(Y,M,A,folder=folder,side_receipt=side_receipt,
        client_bytes=client_bytes,parent_bytes=parent_bytes,trust=trust)
    return Q.project(U,P,J,K,M,C4,g=g,witness=witness,terms=terms,
        last_check_ns=last_check_ns,bill=bill,trust=trust,grant_bytes=grant_bytes,
        grant_cap=grant_cap,issuer_pin=issuer_pin,pair=pair,loader=loader,
        independent_fields=fields,caps=caps)
