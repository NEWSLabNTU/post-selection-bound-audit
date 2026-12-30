"""Writer custodian's private call boundary. No application or reader imports."""


def _need(condition, reason):
    if not condition:
        raise RuntimeError(reason)


class _Services:
    def __init__(self, original, compared):
        self._original, self._compared = original, compared

    def __getattr__(self, name):
        return getattr(self._original, name)

    def enter(self, scope):
        physical = self._original.enter(scope)
        notify = self._compared

        class Lease:
            @property
            def binding(self):
                return physical.binding

            def valid(self, signed, stage):
                ok = physical.valid(signed, stage)
                if ok is True and stage.startswith('confirmed.'):
                    _need(notify(stage[len('confirmed.'):]) is True, 'comparison delivery')
                return ok

            def release(self):
                return physical.release()

        return Lease()


def run(producer_run, *, services, compared, returned, **arguments):
    """Use only around the original producer29i.Run inside its verified loader."""
    _need(callable(compared) and callable(returned), 'private delivery')
    result = producer_run.run_once(services=_Services(services, compared), **arguments)
    _need(type(result) is tuple and len(result) == 3 and type(result[2]) is dict,
          'parent result')
    _need(returned(result[2]) is True, 'receipt delivery')
    return result
