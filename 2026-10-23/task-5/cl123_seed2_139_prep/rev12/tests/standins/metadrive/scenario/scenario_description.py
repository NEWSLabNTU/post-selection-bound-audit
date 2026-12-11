"""STAND-IN.  Any attribute reads as its own name, enough for the real types.py to load; the values mean nothing."""


class _Names(type):
    def __getattr__(cls, name):
        return name


class MetaDriveType(metaclass=_Names):
    pass
