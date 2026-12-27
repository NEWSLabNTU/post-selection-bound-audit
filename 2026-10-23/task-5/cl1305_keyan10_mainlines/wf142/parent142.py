"""CL1305 separate private-parent contract. No filesystem, signing or subprocess primitive."""
def need(ok):
    if not ok: raise ValueError('no admissible parent receipt')
def roster(selected,roster,city_table,vehicle_table,shards,split):
    # Caller authenticates all four independent origins in the permitted split first.
    def unique(rows):
        d={r['recording_id']:r for r in rows}
        need(len(d)==len(rows)==243)
        return d
    a,b,c,d=map(unique,(selected,roster,city_table,vehicle_table))
    need(set(a)==set(b)==set(c)==set(d))
    allowed=set();seen=set()
    for k,x in b.items():
        need(all(type(x[n]) is str and x[n].strip() for n in ('vehicle','date','city','vehicle_day')))
        need(k and a[k]['vehicle_day']==x['vehicle_day']==c[k]['vehicle_day']==d[k]['vehicle_day'])
        need(x['vehicle_day'] not in seen and x['city']==c[k]['city'])
        need(x['vehicle']==d[k]['vehicle'] and x['date']==d[k]['date'])
        seen.add(x['vehicle_day'])
        need(x['shards'])
        for file in x['shards']:
            need(file['member_path'] not in allowed and file['split']==split)
            allowed.add(file['member_path'])
    compare=[(r['recording_id'],r['member_path']) for r in shards if r['split']==split]
    need(len(allowed)==len(shards)==len(compare) and
         sorted(compare)==sorted((k,f['member_path']) for k,x in b.items() for f in x['shards']))
    return True

class Single:
    """Trusted parent API expected by apply_session_r5. Retrieved values belong only to this process."""
    def __init__(self,control,session):
        self.c=control;self.s=session;self.i=0;self.token=None;self.used=False
    def verified_grant_for_this_process(self):
        need(not self.used and self.c.launch_identity_matches(self.s) is True)
        self.used=True
        return self.s.grant
    def verify_and_consume(self,**pins):
        need(self.used and self.token is None and pins==self.s.approved_pins)
        need(self.c.launch_identity_matches(self.s) is True)
        ticket=self.c.consume_and_ack(self.s,pins)
        need(ticket.consumed_for==pins and self.c.verified_external_ack(ticket) is True)
        self.token=ticket.durable_receipt_sha256
        return ticket
    def verified_first_success(self,**query):
        need(self.token and self.i<3 and query['grant_receipt']==self.token)
        need(self.c.launch_identity_matches(self.s) is True)
        expected=dict(self.s.approved_fits[self.i],grant_receipt=self.token)
        need(query==expected and query['system']==20261006+self.i)
        proof=self.c.proven_first_success_and_archive(self.s,query)
        need(self.c.verify_archive_ack(proof) is True and proof.locked_and_archived_for==query)
        self.i+=1
        return proof
    def open_private_staging(self,token,binding):
        need(token and token==self.token and self.i==3)
        need(self.c.launch_identity_matches(self.s) is True and self.s.output==binding)
        need(self.c.isolated_exclusive_no_publish(self.s) is True)
        self.i=4
        return self.c.private_sink(self.s,binding)
