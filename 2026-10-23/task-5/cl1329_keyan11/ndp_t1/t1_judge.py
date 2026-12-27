"""Acceptance rule for the NDPNet T1 joint projection (research 11, 2026-12-22; supplement SUPP_FIRST_READ_FIELDS
section A2, second row).  The registered projection-and-sign item must not stay only as a status field inside
joint.json: a failed or incomplete joint projection fails acceptance and is reported on its own line.

judge(joint) takes the parsed joint.json (main.execute writes j with j['extension'] = projected.joint(...)) and
returns (ok, lines).  ok is True only when
  - extension.projection.status == 'complete' (no passing seed's projection failed, wording loaded),
  - the registered disclosure text from the addendum is non-empty,
  - and with two or more passing seeds and a reading tier: reading_text and the sentence-B clause are non-empty.
Only administrative fields are printed: status, failure stage/category, passing count, tier presence, whether the
texts are present.  No point value, band or support count.
"""


def judge(joint):
    lines = []
    ext = joint.get('extension') if isinstance(joint, dict) else None
    proj = ext.get('projection') if isinstance(ext, dict) else None
    if not isinstance(proj, dict):
        return False, ['JOINT PROJECTION: missing from joint.json']
    status = proj.get('status')
    if status != 'complete':
        f = proj.get('failure') if isinstance(proj.get('failure'), dict) else {}
        lines.append('JOINT PROJECTION: %s (stage %s, category %s)' % (status, f.get('stage'), f.get('category')))
        return False, lines
    site = proj.get('site') if isinstance(proj.get('site'), dict) else {}
    n = proj.get('n_passing')
    disclosure = proj.get('disclosure')
    ok = isinstance(disclosure, str) and bool(disclosure.strip())
    lines.append('JOINT PROJECTION: complete; passing %s; disclosure text %s' % (n, 'present' if ok else 'EMPTY'))
    if isinstance(n, int) and n >= 2:
        tier = site.get('tier')
        if tier is None:
            lines.append('JOINT PROJECTION: no reading tier (reason %r); reading text not applicable' % site.get('reason'))
        else:
            texts = all(isinstance(site.get(k), str) and site.get(k).strip()
                        for k in ('reading_text', 'sentence_B_clause'))
            lines.append('JOINT PROJECTION: tier present; reading text and sentence-B clause %s'
                         % ('present' if texts else 'MISSING'))
            ok = ok and texts
    return ok, lines
