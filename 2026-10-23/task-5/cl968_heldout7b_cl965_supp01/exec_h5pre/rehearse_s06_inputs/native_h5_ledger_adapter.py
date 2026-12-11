"""STAND-IN for the CL968 s05 local rehearsal only."""
class LedgerBackedWriterSession:
    def __init__(self, *a, **k):
        raise RuntimeError("stand-in session must be replaced by the driver stub")
def tree_allocated_bytes(path):
    return 0
