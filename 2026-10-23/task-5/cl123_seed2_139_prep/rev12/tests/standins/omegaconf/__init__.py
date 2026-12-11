"""STAND-IN for omegaconf: fixture YAML files are JSON text, which real YAML also accepts.  It does not parse real YAML."""
import json


class Conf(dict):
    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name)

    def __setattr__(self, name, value):
        self[name] = value

    def __delattr__(self, name):
        del self[name]


def _wrap(value):
    if isinstance(value, dict):
        return Conf({k: _wrap(v) for k, v in value.items()})
    if isinstance(value, list):
        return [_wrap(v) for v in value]
    return value


class OmegaConf:
    @staticmethod
    def load(path):
        with open(path, encoding='utf-8') as handle:
            return _wrap(json.load(handle))

    @staticmethod
    def set_struct(cfg, flag):
        return None

    @staticmethod
    def merge(*configs):
        out = Conf()
        for cfg in configs:
            for key, value in cfg.items():
                out[key] = value
        return out
