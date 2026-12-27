"""Optional S3 callback only. Caller checks host, identity and permits independently."""
class IsolatedS3:
    def __init__(self, hook, finish):
        if not callable(hook) or not callable(finish):
            raise TypeError('S3 requires callback and finalizer')
        self._hook, self._finish = hook, finish
        self.failed_at = None
        self.count = 0
        self.closed = False

    def _drop(self, stage):
        self.failed_at = stage
        self._hook = self._finish = None

    def __call__(self, **row):
        if self.closed:
            raise RuntimeError('S3 spent')
        if self.failed_at is not None:
            return
        try:
            self._hook(**row)
        except Exception:
            self._drop('callback')
        else:
            self.count += 1

    def finish(self):
        if self.closed:
            raise RuntimeError('S3 spent')
        self.closed = True
        if self.failed_at is None:
            try:
                result = self._finish()
                if result['status'] == 'S3_PRIVATE_ONLY':
                    return result
                self.failed_at = 'hold'
            except Exception:
                self.failed_at = 'finalizer'
            finally:
                self._hook = self._finish = None
        return dict(status='S3_HOLD',stage=self.failed_at,completed_callbacks=self.count)
