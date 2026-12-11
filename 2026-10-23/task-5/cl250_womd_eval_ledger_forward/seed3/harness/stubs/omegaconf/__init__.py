"""Local test stub for omegaconf (not installed on this machine); create/to_container are plain deep copies."""
import copy


class OmegaConf:
    @staticmethod
    def create(obj):
        return copy.deepcopy(obj)

    @staticmethod
    def to_container(cfg, resolve=True):
        return copy.deepcopy(cfg)
