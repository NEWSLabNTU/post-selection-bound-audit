"""PC only, research 11, 2026-12-22. Test-only hook (pc_lane5.py --hook check/hook5b.py:record_projection).
Diagnostic for the projection step: projected.seed() catches every exception and returns status 'failed' with a
bounded label (projection_sign.category_of: exception type name, no text).  This hook writes that label, the stage
and the time to admin/projection_<pid>.txt whenever the status is not 'complete'; the returned document is unchanged,
so the run behaves exactly as without the hook.  Never part of a package."""
import json, os, time


def record_projection(env, lanes5):
    import projected
    orig = projected.seed
    path = env.run / 'admin' / ('projection_%d.txt' % os.getpid())

    def seed(*a, **k):
        doc = orig(*a, **k)
        if doc.get('status') != 'complete':
            with open(path, 'a', encoding='utf8') as f:
                f.write(json.dumps(dict(at_ns=time.time_ns(), seed=doc.get('seed'), failure=doc.get('failure'))) + '\n')
        return doc
    projected.seed = seed
