"""STAND-IN for the CL968 s05 local rehearsal only (not the 243 module): names production_entry imports."""
class LedgerConfig:
    @classmethod
    def load(cls, path):
        raise RuntimeError("stand-in LedgerConfig.load must be replaced by the driver stub")
def serve(config):
    raise RuntimeError("stand-in serve")
