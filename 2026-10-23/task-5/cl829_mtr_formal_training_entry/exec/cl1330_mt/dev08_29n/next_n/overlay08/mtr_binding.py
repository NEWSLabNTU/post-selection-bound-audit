"""08 PC candidate. The release authority must separately pin registration and ROOT."""
SEED = 20261008
CHECKPOINT = '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db'
FORMAL = 'cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb'

def __getattr__(name):
    if name in ("PLAN_SHA", "ROOT"):
        raise ImportError("08 release binding not issued: " + name)
    raise AttributeError(name)
