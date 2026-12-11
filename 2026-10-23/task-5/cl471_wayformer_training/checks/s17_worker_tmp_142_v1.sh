# CL548 package, prerequisite 2 (note 02 A.1): do the data loader's workers need a new directory under the temporary directory, and
# what happens when that fails?  Read-only: prints source lines of the standard library and of the bound venv's torch; imports no torch.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
/usr/bin/python3 -I -S -B - <<'SOURCE'
import inspect
import multiprocessing.connection as c
import multiprocessing.queues as q
import multiprocessing.resource_sharer as r
import multiprocessing.reduction as d
for name, fn in (('address', c.arbitrary_address), ('listener', c.Listener.__init__), ('sharer_register', r._ResourceSharer.register),
                 ('sharer_start', r._ResourceSharer._start), ('dupfd', d.DupFd), ('feed', q.Queue._feed), ('feed_error', q.Queue._on_queue_feeder_error)):
    lines, first = inspect.getsourcelines(fn)
    for n, line in enumerate(lines, first):
        print('SOURCE %s %s:%d %s' % (name, inspect.getsourcefile(fn), n, line.rstrip()))
print('DEFAULT_FAMILY %s' % c.default_family)
SOURCE
P=/home/thsxw/cl464/venv310/lib/python3.10/site-packages/torch
for f in multiprocessing/reductions.py multiprocessing/__init__.py utils/data/_utils/worker.py utils/data/dataloader.py; do
  grep -nE '_sharing_strategy *=|def reduce_storage|DupFd\(|file_descriptor|_share_fd_cpu_|data_queue\.put|def _try_get_data|def _get_data|failed_workers|set_sharing_strategy|self\._timeout > 0' "$P/$f" | sed "s#^#TORCH $f:#"
done
echo "AVAIL / $(df -B1 --output=avail / | tail -n 1 | tr -d ' ') iavail=$(df --output=iavail / | tail -n 1 | tr -d ' ')"
echo END_WORKER_TMP
