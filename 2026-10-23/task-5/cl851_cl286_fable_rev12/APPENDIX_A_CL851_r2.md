# CL851 附录 A（r2，脚本生成，逐字抄录，不是审查方的叙述）

收录：修订 11 候选的 cl286_truth.py、cl286_runtime.py、cl286_controller.py、cl286_roles.py、vendor/wrap_cl168.py 全文（逐行带原文件行号），config.json 的相关行，以及审查方为修订 12 提出的性质原文。
未收录：cl286_analysis.py（统计汇总，不写盘、不记账）；cl286_preflight.py（正式访问路径只用到 assert_clean_environment，见 cl286_truth.py 第 1123-1124 行；预检本身不读标签）；vendor/cl168_cross.py（跨种子计算，由 wrap_cl168.py 调用，写入 DATA 下的 staging）；cl286_constructed.py（构造算例，正式访问不调用）。

## cl286_truth.py（1149 行，SHA-256 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed）

```python
    1  """Authenticated CPU truth-stage entry. A subsequent, separately dispatched run supplies the two pinned digests."""
    2  import argparse
    3  import base64
    4  import contextlib
    5  import hashlib
    6  import json
    7  import math
    8  import multiprocessing
    9  import os
   10  import re
   11  import shlex
   12  import shutil
   13  import subprocess
   14  import sys
   15  import threading
   16  import time
   17  import uuid
   18  from pathlib import Path
   19  
   20  import cl286_analysis as AN
   21  from cl286_roles import Roles
   22  from cl286_runtime import (Access, authenticated, checked, csv_rows, digest, load, now, resolved, save_new, write_json)
   23  
   24  
   25  def document_bytes(value):
   26      return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
   27  
   28  
   29  def atomic_bytes(path, body, replace=False):
   30      """Durable publication; an immutable receipt/ack may only be repeated byte-for-byte."""
   31      path = Path(path)
   32      path.parent.mkdir(parents=True, exist_ok=True)
   33      temporary = path.with_name('.' + path.name + '.' + uuid.uuid4().hex + '.tmp')
   34      try:
   35          with temporary.open('xb') as stream:
   36              stream.write(body)
   37              stream.flush()
   38              os.fsync(stream.fileno())
   39          if replace:
   40              os.replace(temporary, path)
   41          else:
   42              try:
   43                  os.link(temporary, path)
   44              except FileExistsError:
   45                  if path.read_bytes() != body:
   46                      raise ValueError('conflicting durable record: ' + str(path))
   47          descriptor = os.open(str(path.parent), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
   48          try:
   49              os.fsync(descriptor)
   50          finally:
   51              os.close(descriptor)
   52      finally:
   53          if temporary.exists():
   54              temporary.unlink()
   55      return hashlib.sha256(body).hexdigest()
   56  
   57  
   58  def atomic_record(path, value, replace=False):
   59      return atomic_bytes(path, document_bytes(value), replace)
   60  
   61  
   62  def optional_record(path):
   63      try:
   64          return load(path)
   65      except FileNotFoundError:
   66          return None
   67  
   68  
   69  def replace_report(path, body):
   70      path = Path(path)
   71      if path.exists():
   72          prior = path.read_bytes()
   73          atomic_bytes(path.parent / 'report_history' / (path.stem + '.' + hashlib.sha256(prior).hexdigest() + path.suffix), prior)
   74      atomic_bytes(path, body.encode('utf-8'), replace=True)
   75  
   76  
   77  
   78  
   79  def persist_role_result(directory, role, result, cfg, auth, synthetic_root=None):
   80      """The existing reduced scalar IPC goes only into the bound DATA area."""
   81      rows = []
   82      if result is not None:
   83          fields = {'P', 'mean', 'worst', 'P32', 'n', 'window_id', 'vehicle_day', 'recording_id', 'L_w', 'H'}
   84          for (method, index), values in result.items():
   85              if method not in AN.METHODS or type(index) is not int or any(set(v) != fields for v in values):
   86                  raise ValueError('invalid scalar-only continuation payload')
   87              rows.append(dict(method=method, index=index, values=values))
   88      root = Path(cfg['paths']['data']).resolve()
   89      if synthetic_root is not None:
   90          attempt = Path(directory)
   91          work = Path(cfg['launch']['work']).resolve()
   92          root = Path(synthetic_root)
   93          relative = attempt.resolve().relative_to(work / 'preflight_runs')
   94          if (attempt != attempt.resolve() or root != attempt or
   95                  len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
   96                  relative.parts[3] != 'rehearsal' or
   97                  any(p.is_symlink() for p in (attempt, *attempt.parents)) or
   98                  not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
   99              raise ValueError('synthetic continuation must use the current preflight attempt')
  100      token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
  101      target = root / 'continuation' / token / (role + '.result.json')
  102      if not target.resolve().is_relative_to(root) or any(p.is_symlink() for p in (root/'continuation', target.parent, target)):
  103          raise ValueError('continuation destination outside bound DATA')
  104      if shutil.disk_usage(root).free < cfg['free_bytes']:
  105          raise ValueError('insufficient DATA continuation capacity')
  106      value = dict(schema=1, role=role, rows=rows, is_none=result is None)
  107      digest_value = atomic_record(target, value)
  108      atomic_record(Path(directory)/(role+'.result.json'), dict(path=str(target), sha256=digest_value,
  109                    freeze_sha256=auth[1], bindings_sha256=auth[3], role=role))
  110      return digest_value
  111  
  112  
  113  
  114  
  115  def recover_role_result(directory, receipt, cfg, auth):
  116      reference = load(Path(directory) / (receipt['role'] + '.result.json'))
  117      if (reference['role'], reference['freeze_sha256'], reference['bindings_sha256'], reference['sha256']) != (
  118              receipt['role'], receipt['freeze_sha256'], receipt['source_sha256'], receipt['resume_result_sha256']):
  119          raise ValueError('continuation reference identity mismatch')
  120      root = Path(cfg['paths']['data']).resolve()
  121      token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
  122      expected = root / 'continuation' / token / (receipt['role'] + '.result.json')
  123      if Path(reference['path']) != expected or expected.resolve() != expected:
  124          raise ValueError('continuation payload outside bound DATA identity')
  125      value = load(checked(reference['path'], reference['sha256']))
  126      if value['schema'] != 1 or value['role'] != receipt['role']:
  127          raise ValueError('continuation payload identity mismatch')
  128      return None if value['is_none'] else {(r['method'], r['index']): r['values'] for r in value['rows']}
  129  
  130  
  131  
  132  
  133  def process_identity(pid, include_command=True):
  134      """Collect basic stat/UID first; optional restricted metadata never erases that identity."""
  135      identity = dict(pid=int(pid))
  136      try:
  137          identity['uid'] = Path('/proc', str(pid)).stat().st_uid
  138          row = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
  139          boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
  140          btime = next(int(x.split()[1]) for x in Path('/proc/stat').read_text().splitlines() if x.startswith('btime '))
  141          identity.update(parent_pid=int(row[1]), process_group=int(row[2]), session=int(row[3]),
  142                          start_ticks=row[19], started_epoch=btime + int(row[19]) / os.sysconf('SC_CLK_TCK'),
  143                          state=row[0], boot_id=boot)
  144          if include_command:
  145              identity['command'] = Path('/proc', str(pid), 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
  146          return identity
  147      except (FileNotFoundError, ProcessLookupError):
  148          return None
  149      except PermissionError as exc:
  150          return dict(identity, observed_state=identity.get('state'), state='unknown',
  151                      error='process metadata permission denied for PID ' + str(pid) + ': ' + str(exc))
  152  
  153  
  154  def process_paths():
  155      try:
  156          return [path for path in Path('/proc').iterdir() if path.name.isdigit()]
  157      except OSError as exc:
  158          raise ValueError('cannot enumerate /proc; ownership unresolved: ' + str(exc)) from exc
  159  
  160  
  161  def process_metadata(identity, name):
  162      try:
  163          return Path('/proc', str(identity['pid']), name).read_bytes()
  164      except (FileNotFoundError, ProcessLookupError):
  165          return None
  166      except PermissionError as exc:
  167          raise ValueError('process ownership unresolved for PID ' + str(identity['pid']) + ': cannot read ' + name) from exc
  168  
  169  
  170  
  171  
  172  def same_process(record):
  173      actual = process_identity(record['pid'], include_command=False)
  174      if actual is not None and actual['state'] == 'unknown':
  175          raise ValueError('process ownership unresolved for PID ' + str(record['pid']) + ': basic identity unreadable')
  176      return actual is not None and (actual['state'] == 'unknown' or actual['state'] != 'Z' and all(
  177          actual.get(key) == record.get(key) for key in ('pid', 'start_ticks', 'boot_id')))
  178  
  179  
  180  
  181  
  182  def group_present(record):
  183      """Read-only session ownership check; never signal a numeric group."""
  184      try:
  185          if Path('/proc/sys/kernel/random/boot_id').read_text().strip() != record['boot_id']:
  186              return False
  187          leader_pid = record.get('session', record['process_group'])
  188          leader = process_identity(leader_pid, include_command=False)
  189          if leader and leader['state'] == 'unknown':
  190              raise ValueError('process ownership unresolved for PID ' + str(leader_pid) + ': basic identity unreadable')
  191          if leader and str(leader['start_ticks']) != str(record['start_ticks']):
  192              return False  # a new session leader reused the old numeric ID
  193          for path in process_paths():
  194              member = process_identity(int(path.name), include_command=False)
  195              if member is None or member['state'] == 'Z':
  196                  continue
  197              if member.get('session') is not None and member['session'] != leader_pid:
  198                  continue
  199              if member.get('start_ticks') is not None and int(member['start_ticks']) < int(record['start_ticks']):
  200                  continue
  201              if member['state'] == 'unknown':
  202                  raise ValueError('process ownership unresolved for PID ' + path.name + ': basic identity unreadable')
  203              if member['boot_id'] == record['boot_id']:
  204                  if record.get('owner_token'):
  205                      raw = process_metadata(member, 'environ')
  206                      if raw is None:
  207                          continue
  208                      environment = raw.split(b'\0')
  209                      if ('CL286_RUN_OWNER=' + record['owner_token']).encode() not in environment:
  210                          continue
  211                  return True
  212          return False
  213      except OSError as exc:
  214          raise ValueError('cannot read /proc ownership metadata: ' + str(exc)) from exc
  215  
  216  
  217  def transport_config(cfg):
  218      value = cfg['transport']
  219      required = ('poll_seconds', 'reconnect_seconds', 'ack_wait_hours', 'heartbeat_seconds')
  220      if set(value) != set(required) or any(type(value[k]) not in (int, float) or not math.isfinite(value[k]) or value[k] <= 0 for k in required):
  221          raise ValueError('invalid transport configuration')
  222      return value
  223  
  224  
  225  def run_directory(cfg, run_id, preflight):
  226      if not re.fullmatch('[A-Za-z0-9_-]+', run_id):
  227          raise ValueError('invalid run id')
  228      root = Path(cfg['launch']['work']).resolve()
  229      directory = root / 'preflight_runs' / run_id if preflight else Path(cfg['paths']['run'])
  230      if not preflight and run_id != 'truth_run_01':
  231          raise ValueError('truth run id must be truth_run_01')
  232      if not directory.resolve().is_relative_to(root) or directory.is_symlink():
  233          raise ValueError('run directory outside this task')
  234      return directory
  235  
  236  
  237  def run_identity(auth, run_id, preflight):
  238      return dict(run_id=run_id, freeze_sha256=auth[1], bindings_sha256=auth[3],
  239                  mode='preflight' if preflight else 'truth')
  240  
  241  
  242  def reject_incomplete_open(directory):
  243      for suffix in ('.draft.json', '.opened.json', '.interrupted.json'):
  244          for marker in Path(directory).glob('*' + suffix):
  245              actual = optional_record(marker.with_name(marker.name[:-len(suffix)] + '.actual.json'))
  246              if actual is None or actual.get('status') != 'completed':
  247                  raise ValueError('opened or possibly opened role has no completed actual receipt; no automatic reopen: ' + marker.name)
  248  
  249  
  250  @contextlib.contextmanager
  251  def startup_lock(directory):
  252      import fcntl
  253      folder = Path(directory).parent / '.cl286_startup' / Path(directory).name
  254      folder.mkdir(parents=True, exist_ok=True)
  255      with (folder / 'lock').open('a+b') as stream:
  256          fcntl.flock(stream, fcntl.LOCK_EX)
  257          yield folder
  258  
  259  
  260  def reconcile_launch(directory, expected, run_lock_held=False):
  261      """Caller holds startup lock. Immutable history is the commit, current is its cache."""
  262      history = sorted((Path(directory) / 'launches').glob('*.json'))
  263      records = []
  264      for generation, path in enumerate(history, 1):
  265          row = load(path)
  266          if (path.name != '%04d.json' % generation or row['generation'] != generation or
  267                  any(row.get(k) != v for k, v in expected.items())):
  268              raise ValueError('launch history identity/generation conflict')
  269          records.append(row)
  270      current = optional_record(Path(directory) / 'launch.json')
  271      if current is not None and current not in records:
  272          raise ValueError('current launch has no immutable history commit')
  273      latest = records[-1] if records else None
  274      if latest is not None and current != latest:
  275          if run_lock_held:
  276              atomic_record(Path(directory) / 'launch.json', latest, replace=True)
  277          else:
  278              import fcntl
  279              with (Path(directory) / 'run.lock').open('a+b') as stream:
  280                  try:
  281                      fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
  282                  except BlockingIOError:
  283                      return latest  # read-only snapshot while a live owner holds the run lock
  284                  atomic_record(Path(directory) / 'launch.json', latest, replace=True)
  285      return latest
  286  
  287  
  288  def starter_present(directory, expected):
  289      requests = {p.stem for p in (Path(directory) / 'launch_requests').glob('*.json')}
  290      if not requests:
  291          return False
  292      for path in process_paths():
  293          row = process_identity(int(path.name), include_command=False)
  294          if row is None or row['state'] == 'Z':
  295              continue
  296          if row.get('uid') is not None and row['uid'] != os.getuid():
  297              continue
  298          if row['state'] == 'unknown':
  299              raise ValueError('process ownership unresolved for PID ' + path.name + ': basic identity unreadable')
  300          command = process_metadata(row, 'cmdline')
  301          if command is None:
  302              continue
  303          args = command.replace(b'\0', b' ').decode('utf-8', 'replace').split()
  304          if '--request' in args and args[args.index('--request') + 1:args.index('--request') + 2] in [[r] for r in requests]:
  305              if expected['freeze_sha256'] in args and expected['bindings_sha256'] in args:
  306                  return True
  307      return False
  308  
  309  
  310  def no_role_attempt(directory, expected):
  311      launch = optional_record(Path(directory) / 'launch.json')
  312      if launch is None or any(launch.get(k) != v for k, v in expected.items()):
  313          raise ValueError('truth-free preparation has no matching launch identity')
  314      if any(list(Path(directory).glob(pattern)) for pattern in ('*.draft.json', '*.opened.json', '*.actual.json', '*.interrupted.json', 'journal/*_[ABC]*.receipt.json')):
  315          raise ValueError('role evidence forbids preparation replay')
  316  
  317  
  318  def continuation_eligible(directory, expected):
  319      """Eligibility is deliberately separate from access reconciliation."""
  320      if expected['mode'] == 'truth':
  321          reject_incomplete_open(directory)
  322          for path in Path(directory).glob('*.actual.json'):
  323              actual = load(path)
  324              stem = '%03d_%s' % (FileJournal.sequence(actual['role']), actual['role'])
  325              if actual.get('status') != 'completed' or not (Path(directory) / 'journal' / (stem + '.receipt.json')).exists():
  326                  raise ValueError('every attempted role must be completed and reconciled before continuation')
  327      terminal = optional_record(Path(directory) / 'terminal.json')
  328      if terminal and terminal['status'] not in ('interrupted', 'paused_training', 'ack_timeout'):
  329          raise ValueError('completed/failed run cannot continue; inspect or attach instead')
  330      for path in sorted((Path(directory) / 'journal').glob('*.receipt.json')):
  331          envelope = load(path)
  332          ack_path = path.with_name(path.name.replace('.receipt.json', '.ack.json'))
  333          if not ack_path.exists():
  334              raise ValueError('reconcile and acknowledge all accesses before continuation')
  335          validate_ack(envelope, load(ack_path))
  336          if expected['mode'] == 'truth':
  337              actual = optional_record(Path(directory) / (envelope['role'] + '.actual.json'))
  338              if actual is None or actual.get('status') != 'completed' or envelope['payload'].get('status') != 'completed':
  339                  raise ValueError('incomplete logged role cannot continue')
  340  
  341  
  342  def reconcile_accesses(directory, expected, transport, launch):
  343      """Only metadata is inspected; payloads/outputs are never opened here."""
  344      import fcntl
  345      with (Path(directory) / 'run.lock').open('a+b') as stream:
  346          try:
  347              fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
  348          except BlockingIOError:
  349              return
  350          if launch and (same_process(launch) or group_present(launch)) or starter_present(directory, expected):
  351              return
  352          if expected['mode'] == 'preflight':
  353              return
  354          roles = [(f'A{i}', seed, None) for i, seed in enumerate(AN.SEEDS, 1)] + [
  355              (r + str(i), seed, eps) for i, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1) for r in ('B', 'C')]
  356          for role, seed, eps in roles:
  357              path = Path(directory) / 'journal' / ('%03d_%s.receipt.json' % (FileJournal.sequence(role), role))
  358              if path.exists():
  359                  continue  # the published receipt is authoritative, even when child exit altered its status
  360              if not any((Path(directory) / (role + s)).exists() for s in ('.actual.json', '.draft.json', '.opened.json', '.interrupted.json')):
  361                  continue
  362              payload = interrupted_receipt(directory, role, seed, eps)
  363              for key, value in (('freeze_sha256', expected['freeze_sha256']), ('source_sha256', expected['bindings_sha256'])):
  364                  if key in payload and payload[key] != value:
  365                      raise ValueError('orphan receipt identity differs')
  366                  payload[key] = value
  367              envelope = dict(expected, sequence=FileJournal.sequence(role), role=role, payload=payload,
  368                              created_at=now(), expires_epoch=time.time() + 3600 * transport['ack_wait_hours'],
  369                              reconciled_from='retained actual/draft/open metadata')
  370              envelope['payload_sha256'] = hashlib.sha256(document_bytes(payload)).hexdigest()
  371              atomic_record(path, envelope)
  372  
  373  
  374  class AcknowledgementTimeout(TimeoutError):
  375      """Only FileJournal.exchange raises this when its retained acknowledgement deadline expires."""
  376  
  377  
  378  class RunSession:
  379      """A process-held lock and append-only launch history surround one execution attempt."""
  380      def __init__(self, auth, cfg, run_id, preflight, continuing=False, request=None, journal_sha=None):
  381          self.directory = run_directory(cfg, run_id, preflight)
  382          self.identity = run_identity(auth, run_id, preflight)
  383          self.transport = transport_config(cfg)
  384          self.auth = auth
  385          self.continuing, self.request, self.journal_sha = continuing, request, journal_sha
  386          self.phase, self.error = 'starting', None
  387          self.done = threading.Event()
  388  
  389      def __enter__(self):
  390          import fcntl
  391          self.directory.mkdir(parents=True, exist_ok=True)
  392          self.lock = (self.directory / 'run.lock').open('a+b')
  393          try:
  394              fcntl.flock(self.lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
  395              with startup_lock(self.directory) as folder:
  396                  previous = reconcile_launch(self.directory, self.identity, run_lock_held=True)
  397                  if self.continuing:
  398                      intent = optional_record(folder / 'identity.json')
  399                      if previous is None and (intent != self.identity or any(self.directory.glob('*.actual.json'))):
  400                          raise ValueError('continue identity differs or launch record missing')
  401                      if previous and (same_process(previous) or group_present(previous)):
  402                          raise ValueError('original run or its child process group is still alive')
  403                      continuation_eligible(self.directory, self.identity)
  404                      self.journal_sha = previous.get('journal_sha256') if previous else self.journal_sha
  405                  elif previous is not None:
  406                      raise ValueError('run directory already launched; use attach or reviewed continue')
  407                  self.generation = previous['generation'] + 1 if previous else 1
  408                  self.launch = dict(self.identity, **process_identity(os.getpid()), generation=self.generation,
  409                                     started=now(), request=self.request, journal_sha256=self.journal_sha,
  410                                     owner_token=os.environ.get('CL286_RUN_OWNER'))
  411                  atomic_record(self.directory / 'launches' / ('%04d.json' % self.generation), self.launch)
  412                  atomic_record(self.directory / 'launch.json', self.launch, replace=True)
  413              self.beat()
  414              self.thread = threading.Thread(target=self.pulse, daemon=True)
  415              self.thread.start()
  416              return self
  417          except BaseException:
  418              self.lock.close()
  419              raise
  420  
  421      def beat(self):
  422          atomic_record(self.directory / 'heartbeat.json', dict(self.identity, pid=os.getpid(),
  423                        generation=self.generation, at=now(), phase=self.phase), replace=True)
  424  
  425      def pulse(self):
  426          while not self.done.wait(self.transport['heartbeat_seconds']):
  427              try:
  428                  self.beat()
  429              except BaseException as exc:
  430                  self.error = str(exc)
  431                  return
  432  
  433      def __exit__(self, kind, error, tb):
  434          self.done.set()
  435          self.thread.join()
  436          heartbeat_failure = error is None and self.error is not None
  437          if heartbeat_failure:
  438              error = ValueError('heartbeat persistence failed: ' + self.error)
  439          status = 'completed' if error is None else ('ack_timeout' if isinstance(error, AcknowledgementTimeout) else 'paused_training' if getattr(error, 'training_pause', False) else 'failed')
  440          terminal = dict(self.identity, generation=self.generation, ended=now(), status=status,
  441                          rc=0 if error is None else 75 if status == 'paused_training' else 1,
  442                          error=None if error is None else str(error), heartbeat_error=self.error)
  443          try:
  444              atomic_record(self.directory / 'terminals' / ('%04d.json' % self.generation), terminal)
  445              atomic_record(self.directory / 'terminal.json', terminal, replace=True)
  446              if error is not None and not (self.directory / 'STOP_REPORT_CL286.md').exists():
  447                  save_new(self.directory / 'STOP_REPORT_CL286.md', '# CL286 stopped\n\n' + str(error) + '\n')
  448          finally:
  449              self.lock.close()
  450          if heartbeat_failure:
  451              raise error
  452  
  453  
  454  class FileJournal:
  455      def __init__(self, session):
  456          self.session = session
  457          self.directory = session.directory / 'journal'
  458          self.directory.mkdir(exist_ok=True)
  459  
  460      @staticmethod
  461      def sequence(role):
  462          roles = ['A1', 'A2', 'A3'] + [r + str(i) for i in range(1, 7) for r in ('B', 'C')]
  463          return 1 if role == 'PREFLIGHT' else roles.index(role) + 1
  464  
  465      def exchange(self, payload, role):
  466          seq = self.sequence(role)
  467          stem = '%03d_%s' % (seq, role)
  468          path = self.directory / (stem + '.receipt.json')
  469          if path.exists():
  470              envelope = load(path)
  471              if envelope['payload'] != payload:
  472                  raise ValueError('receipt differs from persisted receipt')
  473          else:
  474              envelope = dict(self.session.identity, sequence=seq, role=role, payload=payload,
  475                              created_at=now(), expires_epoch=time.time() + 3600 * self.session.transport['ack_wait_hours'])
  476              envelope['payload_sha256'] = hashlib.sha256(document_bytes(payload)).hexdigest()
  477              atomic_record(path, envelope)
  478          if any(envelope[k] != v for k, v in self.session.identity.items()):
  479              raise ValueError('receipt identity differs from run')
  480          deadline = time.monotonic() + max(0, min(3600 * self.session.transport['ack_wait_hours'], envelope['expires_epoch'] - time.time()))
  481          self.session.phase = 'waiting for acknowledgement ' + stem
  482          ack_path = self.directory / (stem + '.ack.json')
  483          while True:
  484              if self.session.error:
  485                  raise ValueError('heartbeat persistence failed: ' + self.session.error)
  486              if ack_path.exists():
  487                  ack = load(ack_path)
  488                  validate_ack(envelope, ack)
  489                  self.session.phase = 'running'
  490                  return ack['acknowledgement']
  491              if time.monotonic() >= deadline:
  492                  raise AcknowledgementTimeout('24-hour acknowledgement deadline expired: ' + stem)
  493              time.sleep(min(self.session.transport['poll_seconds'], max(0, deadline - time.monotonic())))
  494  
  495      def __call__(self, receipt):
  496          return self.exchange(receipt, receipt['role'])
  497  
  498      def preflight(self, run_id):
  499          path = self.directory / '001_PREFLIGHT.receipt.json'
  500          payload = load(path)['payload'] if path.exists() else dict(id=run_id, nonce=uuid.uuid4().hex)
  501          return self.exchange(payload, 'PREFLIGHT')
  502  
  503  
  504  def validate_ack(envelope, response):
  505      keys = ('run_id', 'freeze_sha256', 'bindings_sha256', 'mode', 'sequence', 'role', 'payload_sha256')
  506      if any(response.get(k) != envelope[k] for k in keys):
  507          raise ValueError('acknowledgement does not identify this receipt')
  508      ack = response.get('acknowledgement', {})
  509      if envelope['role'] == 'PREFLIGHT':
  510          if (ack.get('id'), ack.get('nonce')) != (envelope['payload']['id'], envelope['payload']['nonce']):
  511              raise ValueError('preflight acknowledgement nonce/id mismatch')
  512          if ack.get('desktop_checks_passed') is not True or not re.fullmatch('[0-9a-f]{64}', ack.get('desktop_sha256', '')):
  513              raise ValueError('desktop evidence acknowledgement missing')
  514          if not re.fullmatch('[0-9a-f]{64}', ack.get('sha256', '')) or type(ack.get('last')) is not int:
  515              raise ValueError('preflight journal acknowledgement invalid')
  516      elif ack.get('role') != envelope['role'] or not re.fullmatch('[0-9a-f]{64}', ack.get('after_sha256', '')):
  517          raise ValueError('authoritative journal acknowledgement invalid')
  518  
  519  
  520  def detached_argv(auth, run_id, preflight, continuing, request, journal_sha):
  521      argv = [sys.executable, '-B', str(Path(__file__).resolve())]
  522      for name, value in zip(('freeze', 'freeze-sha', 'bindings', 'bindings-sha'), auth[:4]):
  523          argv += ['--' + name, value]
  524      argv += ['--run-id', run_id, '--request', request]
  525      if preflight:
  526          argv += ['--preflight', '--journal-sha', journal_sha]
  527      if continuing:
  528          argv += ['--continue', run_id]
  529      return argv
  530  
  531  
  532  def transport_operation(auth, cfg, operation, request):
  533      """Short SSH request. No request starts a role except the explicit launch operation."""
  534      run_id, preflight = request['run_id'], request['mode'] == 'preflight'
  535      if request['mode'] not in ('preflight', 'truth'):
  536          raise ValueError('invalid run mode')
  537      expected = run_identity(auth, run_id, preflight)
  538      directory = run_directory(cfg, run_id, preflight)
  539      if operation == 'launch':
  540          continuing = request.get('continue', False)
  541          nonce = request['request']
  542          if not re.fullmatch('[a-f0-9]{32}', nonce):
  543              raise ValueError('invalid launch request')
  544          with startup_lock(directory) as folder:
  545              intent = optional_record(folder / 'identity.json')
  546              if directory.exists() and intent is None:
  547                  raise ValueError('existing run directory has no authenticated startup intent')
  548              atomic_record(folder / 'identity.json', expected)
  549              atomic_record(folder / (nonce + '.request.json'), request)
  550              directory.mkdir(parents=True, exist_ok=True)
  551              prior = reconcile_launch(directory, expected)
  552              committed = [load(p) for p in (directory / 'launches').glob('*.json') if load(p).get('request') == nonce]
  553              if committed:
  554                  return dict(expected, launched_pid=committed[0]['pid'], request=nonce, committed_generation=committed[0]['generation'])
  555              if starter_present(directory, expected) or prior and (same_process(prior) or group_present(prior)):
  556                  raise ValueError('continue requires the same identity and no living run/group')
  557              if continuing:
  558                  continuation_eligible(directory, expected)
  559              elif prior is not None:
  560                  raise ValueError('run directory already launched; use attach or reviewed continue')
  561              request_path = directory / 'launch_requests' / (nonce + '.json')
  562              saved = optional_record(request_path)
  563              if saved and saved['request'] != request:
  564                  raise ValueError('launch request differs from retained intent')
  565              atomic_record(request_path, saved or dict(expected, at=now(), request=request))
  566              argv = detached_argv(auth, run_id, preflight, continuing, nonce, request.get('journal_sha256'))
  567              command = shlex.join(['setsid', 'nohup', 'env', 'OPENBLAS_NUM_THREADS=1', 'OMP_NUM_THREADS=1',
  568                                    'MKL_NUM_THREADS=1', 'CL286_RUN_OWNER=' + hashlib.sha256(document_bytes(dict(expected, request=nonce))).hexdigest(), 'nice', '-n', '19'] + argv)
  569              command += ' >> ' + shlex.quote(str(directory / 'run.log')) + ' 2>&1 < /dev/null & echo $!'
  570              child = subprocess.run(['/bin/sh', '-c', command], capture_output=True, text=True, timeout=10, check=True)
  571              return dict(expected, launched_pid=int(child.stdout.strip()), request=nonce)
  572      if not directory.exists():
  573          return dict(expected, state='absent', receipts=[])
  574      with startup_lock(directory):
  575          launch = reconcile_launch(directory, expected)
  576      if launch and any(launch[k] != v for k, v in expected.items()):
  577          raise ValueError('remote launch identity differs')
  578      if operation == 'ack':
  579          stem = request['stem']
  580          if not re.fullmatch('[0-9]{3}_(?:[ABC][1-6]|PREFLIGHT)', stem):
  581              raise ValueError('invalid acknowledgement name')
  582          receipt = load(directory / 'journal' / (stem + '.receipt.json'))
  583          validate_ack(receipt, request['ack'])
  584          path = directory / 'journal' / (stem + '.ack.json')
  585          atomic_record(path, request['ack'])
  586          return dict(expected, ack=load(path), sha256=digest(path))
  587      if operation not in ('poll', 'reconcile'):
  588          raise ValueError('unknown transport operation')
  589      if operation == 'reconcile':
  590          with startup_lock(directory):
  591              launch = reconcile_launch(directory, expected)
  592              reconcile_accesses(directory, expected, transport_config(cfg), launch)
  593      records = []
  594      for path in sorted((directory / 'journal').glob('*.receipt.json')):
  595          stem = path.name[:-len('.receipt.json')]
  596          ack_path = path.with_name(stem + '.ack.json')
  597          records.append(dict(stem=stem, receipt=load(path), ack=load(ack_path) if ack_path.exists() else None))
  598      terminal = optional_record(directory / 'terminal.json')
  599      if terminal and (not launch or terminal['generation'] != launch['generation']):
  600          terminal = None
  601      return dict(expected, state='running' if launch and (same_process(launch) or group_present(launch)) else 'starting' if launch is None and starter_present(directory, expected) else 'exited',
  602                  launch=launch, heartbeat=optional_record(directory / 'heartbeat.json'),
  603                  terminal=terminal, receipts=records,
  604                  reports=[n for n in ('PREFLIGHT_REPORT_CL286.md', 'REPORT_CL286.md', 'STOP_REPORT_CL286.md') if (directory / n).exists()])
  605  
  606  
  607  def mean_band(roles, rows, field):
  608      agg = AN.M(roles.D, roles.ES, rows, field)
  609      if agg is None:
  610          return {'point': None, 'band': None, 'reason': 'no eligible windows'}
  611      band = roles.D.band(roles.SI, agg, roles.city)
  612      return {'point': agg['total'], 'band': [band['ci_low'], band['ci_high']] if band['usable'] else None,
  613              'reasons': band['reasons'], 'n_windows': agg['n_windows'], 'n_days': agg['n_days']}
  614  
  615  
  616  def search_summary(roles, seed, data, db):
  617      src = roles.seed(seed)
  618      want, selected = roles.u32_support(seed)
  619      out = {m: {} for m in AN.METHODS}
  620      for (m, ai), rows in data.items():
  621          aligned = [r for r in rows if r['L_w'] >= 32]
  622          if {r['window_id'] for r in aligned} != want:
  623              raise ValueError(f'{seed}: U32 window identities differ')
  624          rep = [r for r in rows if r['L_w']]
  625          ratio = AN.paired_ratios(AN.M(roles.D, roles.ES, rows, 'P'), AN.M(roles.D, roles.ES, rows, 'H'), db)
  626          s = {field: mean_band(roles, rows, field) for field in ('P', 'mean', 'worst')}
  627          s.update(rho=AN.estimate(ratio['point'], ratio['band']), P32=mean_band(roles, aligned, 'P32'),
  628                   U32=AN.number(selected['value']), H=ratio['den_point'], n_replaceable=len(rep),
  629                   spearman=roles.X.spearman([r['P'] for r in rep], [r['H'] for r in rep]))
  630          out[m][str(roles.F.AMPS[m][ai])] = s
  631      return out
  632  
  633  
  634  def persist_raw_gains(directory, role, seed, roles, cfg, auth, synthetic_root=None):
  635      """Optional Top-1 gain artifact; an ordinary write failure cannot invalidate a role."""
  636      temporary, created = None, False
  637      try:
  638          import io
  639          import numpy as np
  640          root = Path(cfg['paths']['data']).resolve()
  641          if synthetic_root is not None:
  642              attempt = Path(directory)
  643              work = Path(cfg['launch']['work']).resolve()
  644              root = Path(synthetic_root)
  645              relative = attempt.resolve().relative_to(work / 'preflight_runs')
  646              if (attempt != attempt.resolve() or root != attempt or
  647                      len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
  648                      relative.parts[3] != 'rehearsal' or
  649                      any(p.is_symlink() for p in (attempt, *attempt.parents)) or
  650                      not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
  651                  raise ValueError('synthetic raw gains must use the current preflight attempt')
  652          token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
  653          target = root / 'raw_gains' / token / (role + '.npz')
  654          if not re.fullmatch(r'A[123]', role):
  655              raise ValueError('raw gains require a bound A role')
  656          if (not target.resolve().is_relative_to(root) or
  657                  any(p.is_symlink() for p in (root/'raw_gains', target.parent, target)) or
  658                  any('confirmation' in part.casefold() or 'sealed' in part.casefold() for part in target.parent.parts)):
  659              raise ValueError('raw gain destination outside allowed DATA identity')
  660          if target.exists():
  661              raise FileExistsError('raw gain destination already exists')
  662          raw = roles.raw_gains
  663          windows = raw['windows']
  664          arrays, shares = {}, []
  665          for (method, index), value in raw['shares'].items():
  666              key = method + '_' + str(index)
  667              gains = np.concatenate(value['chunks'])
  668              offsets = np.asarray(value['offsets'], dtype=np.int64)
  669              if (gains.dtype != np.dtype('float64') or gains.ndim != 1 or
  670                      len(offsets) != len(windows) + 1 or offsets[0] != 0 or
  671                      offsets[-1] != len(gains) or np.any(offsets[1:] < offsets[:-1])):
  672                  raise ValueError('invalid raw gain array or offset shape')
  673              arrays[key + '_gains'] = gains
  674              arrays[key + '_offsets'] = offsets
  675              shares.append(dict(method=method, amplitude_index=index, amplitude=value['amplitude'],
  676                                 draws=int(len(gains)), gains_key=key + '_gains', offsets_key=key + '_offsets'))
  677          metadata = dict(schema=1, metric='Top-1 ADE gain', units='mm', role=role, seed=seed,
  678                          freeze_sha256=auth[1], bindings_sha256=auth[3], shares=shares,
  679                          window_order='positive-L_w windows in UTF-8 window_id order',
  680                          draw_order='score_draws score[1] in original ascending q order; values are not sorted')
  681          arrays['window_ids_utf8'] = np.frombuffer(json.dumps(windows, ensure_ascii=False).encode('utf-8'), dtype=np.uint8)
  682          arrays['metadata_utf8'] = np.frombuffer(json.dumps(metadata, ensure_ascii=False, sort_keys=True).encode('utf-8'), dtype=np.uint8)
  683          buffer = io.BytesIO()
  684          np.savez(buffer, **arrays)
  685          body = buffer.getbuffer()
  686          needed = len(body)
  687          available = shutil.disk_usage(root).free
  688          if available - needed < cfg['free_bytes']:
  689              return dict(status='not_written', reason='insufficient free space for raw gains: available=' + str(available) + '; pending=' + str(needed) + '; threshold=' + str(cfg['free_bytes']))
  690          success = dict(status='written', path=str(target), bytes=needed, sha256=hashlib.sha256(body).hexdigest())
  691          target.parent.mkdir(parents=True, exist_ok=True)
  692          temporary = target.with_name('.' + target.name + '.' + uuid.uuid4().hex + '.tmp')
  693          with temporary.open('xb') as stream:
  694              created = True
  695              stream.write(body)
  696              stream.flush()
  697              os.fsync(stream.fileno())
  698          os.rename(temporary, target)
  699          temporary = None
  700          return success
  701      except Exception as exc:
  702          reason = type(exc).__name__ + ': ' + str(exc)
  703          if created and temporary is not None:
  704              try:
  705                  temporary.unlink(missing_ok=True)
  706              except Exception as cleanup:
  707                  reason += '; temporary cleanup failed: ' + type(cleanup).__name__ + ': ' + str(cleanup)
  708          return dict(status='not_written', reason=reason)
  709  
  710  
  711  def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir, synthetic_root=None):
  712      """One independent child per authorized role, one completion receipt even after an exception."""
  713      receipt = {'role': role, 'seed': seed, 'epsilon': epsilon, 'start': now(), 'opens': 0, 'closes': 0,
  714                 'gets': 0, 'unique_windows': 0, 'status': 'stopped', 'purpose': 'scoring'}
  715      access, result = None, None
  716      try:
  717          cfg, binding, _ = authenticated(*auth_args)
  718          roles = create_roles(cfg, binding)
  719          if getattr(roles, 'synthetic', False):
  720              receipt.update(kind='合成，不是结果', development_h5_opens=0, development_gets=0,
  721                             identity_scope='synthetic stand-in; no measured development H5 identity')
  722          windows = roles.roster(seed)
  723          wanted = [k for k, w in windows.items() if role[0] != 'A' or int(w['L_w']) > 0]
  724          receipt.update(planned_windows=len(wanted), h5_path=roles.paths['h5'], cache=roles.cache,
  725                         unlock=roles.seed(seed)['unlock'], unlock_sha256=digest(roles.seed(seed)['unlock']),
  726                         source_sha256=auth_args[3], freeze_sha256=auth_args[1], driver_sha256=digest(__file__))
  727          receipt.update(driver_path=str(Path(__file__).resolve()), split=cfg['split'],
  728                         expected_h5_sha256=cfg['h5_sha256'], inputs=roles.input_identities(seed, epsilon),
  729                         authorities=cfg.get('access_authorities', []),
  730                         freeze_path=auth_args[0], freeze_signed_at=freeze_time(auth_args[0]),
  731                         epsilon_index=None if epsilon is None else AN.EPS.index(epsilon),
  732                         clock='241 server local clock, explicit UTC offset', products={},
  733                         product_disposition='A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only' if epsilon is None else 'pending')
  734          if synthetic_root is not None and role.startswith('A'):
  735              receipt['product_disposition'] = 'A: synthetic scalar continuation payload and reference in the current preflight attempt'
  736          write_json(Path(run_dir) / (role + '.draft.json'), receipt)
  737          access = Access(roles.factory, receipt, wanted, cfg['h5_sha256'] if role == 'A1' else None,
  738                          Path(run_dir) / (role + '.opened.json'))
  739          if role.startswith('A'):
  740              result = roles.search(seed, access, windows)
  741          elif role.startswith('B'):
  742              roles.score(seed, epsilon, access)
  743          else:
  744              roles.describe(seed, epsilon, access)
  745          access.finish()
  746          if epsilon is not None:
  747              folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
  748              receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()}
  749          receipt['status'] = 'completed'
  750      except BaseException as exc:
  751          receipt['error'] = f'{type(exc).__name__}: {exc}'
  752      finally:
  753          if access:
  754              try:
  755                  access.close()
  756              except Exception as exc:
  757                  receipt.update(status='stopped', error=f'close failed: {exc}')
  758          if epsilon is not None and 'roles' in locals():
  759              folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
  760              try:
  761                  receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()} if folder.exists() else {}
  762              except Exception as exc:
  763                  receipt['product_inventory_error'] = str(exc)
  764                  receipt['status'] = 'stopped'
  765              receipt['product_disposition'] = 'complete, subject to later reconciliation' if receipt['status'] == 'completed' else 'partial, retained unofficial; do not use'
  766          receipt['end'] = now()
  767          try:
  768              if 'cfg' in locals():
  769                  receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result, cfg, auth_args, synthetic_root=synthetic_root)
  770                  if role.startswith('A') and receipt['status'] == 'completed':
  771                      receipt['raw_gains'] = persist_raw_gains(run_dir, role, seed, roles, cfg, auth_args, synthetic_root=synthetic_root)
  772          except BaseException as exc:
  773              receipt.update(status='stopped', error='continuation payload persistence failed: ' + str(exc))
  774          atomic_record(Path(run_dir) / (role + '.actual.json'), receipt)
  775          send.send((receipt, result))
  776          send.close()
  777  
  778  
  779  def child_role(auth_args, create_roles, role, seed, epsilon, run_dir):
  780      ctx = multiprocessing.get_context('spawn')
  781      receive, send = ctx.Pipe(duplex=False)
  782      child = ctx.Process(target=run_role, args=(send, auth_args, create_roles, role, seed, epsilon, run_dir))
  783      child.start()
  784      send.close()
  785      try:
  786          try:
  787              receipt, result = receive.recv()
  788              received = True
  789          except EOFError:
  790              received = False
  791              receipt, result = interrupted_receipt(run_dir, role, seed, epsilon), None
  792      finally:
  793          receive.close()
  794          child.join()
  795      if child.exitcode:
  796          verified = False
  797          if (received and receipt.get('status') == 'completed'
  798                  and receipt.get('role') == role and receipt.get('seed') == seed
  799                  and 'epsilon' in receipt and receipt['epsilon'] == epsilon
  800                  and receipt.get('freeze_sha256') == auth_args[1]
  801                  and receipt.get('source_sha256') == auth_args[3]):
  802              try:
  803                  actual_digest = digest(Path(run_dir) / (role + '.actual.json'))
  804                  verified = actual_digest == hashlib.sha256(document_bytes(receipt)).hexdigest()
  805              except (OSError, ValueError, TypeError):
  806                  verified = False
  807          receipt['child_exitcode'] = child.exitcode
  808          if not verified:
  809              receipt.update(status='stopped', error=receipt.get('error', '') + f'; child exit {child.exitcode}')
  810      return receipt, result
  811  
  812  
  813  def freeze_time(path):
  814      text = Path(path).read_text(encoding='utf-8')
  815      marker = '\n\u0060\u0060\u0060json\n'
  816      return json.loads(text.split(marker)[1].split('\n\u0060\u0060\u0060')[0]).get('signed_at', 'synthetic / see signed record')
  817  
  818  
  819  
  820  
  821  def interrupted_receipt(run_dir, role, seed, epsilon):
  822      base = Path(run_dir)
  823      actual = base / (role + '.actual.json')
  824      if actual.exists():
  825          return load(actual)
  826      retained = base / (role + '.interrupted.json')
  827      if retained.exists():
  828          return load(retained)
  829      r = dict(role=role, seed=seed, epsilon=epsilon, opens=None, gets=None, unique_windows=None, closes=None)
  830      evidence = {}
  831      for suffix in ('.draft.json', '.opened.json'):
  832          path = base / (role + suffix)
  833          if path.exists():
  834              evidence[path.name] = dict(bytes=path.stat().st_size, sha256=digest(path))
  835              try:
  836                  r.update(load(path))
  837              except (ValueError, UnicodeError):
  838                  evidence[path.name]['incomplete_json'] = True
  839      marker = evidence.get(role + '.opened.json')
  840      confirmed = marker is not None and not marker.get('incomplete_json')
  841      r.update(opens=1 if confirmed else None, gets=None, unique_windows=None, closes=None,
  842               access_uncertain=not confirmed, read_state='已打开，读取数未知' if confirmed else '可能已打开，次数不明',
  843               error='已打开，读取数未知；读取数 ≤ 计划数' if confirmed else '不确定访问：构造函数可能已打开，缺失完整打开标记',
  844               status='stopped', end=now(), recovery='preserve evidence; no automatic reopen', recovery_evidence=evidence)
  845      if not evidence:
  846          r.update(opens=0, access_uncertain=False, read_state='未打开', error='child exited before any pre-open intent was retained')
  847      atomic_record(retained, r)
  848      return r
  849  
  850  
  851  def verify_products(products):
  852      for name, sha in products.items():
  853          checked(name, sha)
  854  
  855  
  856  def extra_retest(roles, rows):
  857      valid = [r for r in rows if int(r['L_w']) > 0]
  858      rho = [dict(r, rho_D=float(r['rho_D'])) for r in valid if r['rho_D'] != '']
  859      same = sum(int(r['same_a']) for r in valid)
  860      err = [dict(r, absdJ0=float(r['absdJ0'])) for r in rows]
  861      return {'headroom_spearman': roles.X.spearman([float(r['H_s']) for r in valid], [float(r['H_t']) for r in valid]),
  862              'rho_D': mean_band(roles, rho, 'rho_D'), 'rho_excluded': len(valid) - len(rho),
  863              'same_action': [same, len(valid), same / len(valid) if valid else None],
  864              'native_abs_change': mean_band(roles, err, 'absdJ0')}
  865  
  866  
  867  def point_average(values):
  868      return sum(values) / len(values) if all(AN.finite(x) for x in values) else None
  869  
  870  
  871  def render(report):
  872      lines = ['# CL286 noise controls', '', '## Search', ''] + report['search_sentences']
  873      lines += ['', '## Retest', ''] + report['retest_sentences']
  874      if report['retest_rule'][0] == 'N2-0':
  875          lines.append('Retest prerequisite failed or unavailable. Investigate the recorded gate and checkpoint status.')
  876      numbers = {k: v for k, v in report.items() if k not in ('search_sentences', 'retest_sentences')}
  877      lines += ['', '## Registered aggregate results', '', '\u0060\u0060\u0060json',
  878                json.dumps(numbers, ensure_ascii=False, indent=2, allow_nan=False), '\u0060\u0060\u0060', '']
  879      return '\n'.join(lines)
  880  
  881  
  882  def cross_output_verified(roles, seed, epsilon, base):
  883      """Adoption requires the unchanged wrapper's complete promotion and reconciliation evidence."""
  884      out, staging, src = base / 'out', base / 'staging', roles.seed(seed)
  885      values = load(out / 'WRAPPER_VALUES.json')
  886      checks = load(out / 'RUN_CHECKS.json')
  887      files = values['copied_files']
  888      if (not files or len(set(files)) != len(files) or any(Path(n).name != n for n in files) or
  889              set(p.name for p in out.iterdir()) != set(files) | {'WRAPPER_VALUES.json'} or
  890              set(p.name for p in staging.iterdir()) != set(files)):
  891          raise ValueError('incomplete CL168 promoted set')
  892      for name in files:
  893          if (out / name).is_symlink() or (staging / name).is_symlink() or digest(out / name) != digest(staging / name):
  894              raise ValueError('CL168 promotion bytes differ')
  895      m = 3.2495481599264366
  896      if (values['original'] != dict(path=roles.paths['cross'], sha256=roles.W.CL168_SHA) or
  897              values['original_rc'] != 0 or checks['reconcile']['ok'] is not True or
  898              values['m_consistency'] != dict(module_M_MM=m, classify_default_m=m, RUN_CHECKS_m_mm=m, equal=True) or
  899              checks['checks']['m_mm'] != m or values['staging'] != str(staging) or
  900              values['replaced']['SEED_S'] != seed or values['replaced']['SEED_T'] != f'{seed}-eps{AN.EPS.index(epsilon)}'):
  901          raise ValueError('CL168 wrapper reconciliation/identity differs')
  902      inputs = dict(actions_a=src['actions'], windows_a=src['windows'],
  903                    actions_b=str(base / 'scoring/actions.csv'), windows_b=str(base / 'scoring/windows.csv'))
  904      if values['inputs'] != inputs:
  905          raise ValueError('CL168 wrapper input paths differ')
  906      for key, path in inputs.items():
  907          registered = key.replace('_a', '_s').replace('_b', '_t')
  908          if values['replaced']['REGISTERED'][registered]['value'] != digest(path):
  909              raise ValueError('CL168 wrapper input digest differs')
  910      for label, path in ((seed, src['t1']), (f'{seed}-eps{AN.EPS.index(epsilon)}', str(base / 'desc/T1_B1.csv'))):
  911          if values['replaced']['RECON'][label]['value'] != roles.W.read_t1b1(path)[0]:
  912              raise ValueError('CL168 wrapper T1 reconciliation differs')
  913      roles.verify_scores(base)
  914      roles.cross_guard(src, base)
  915      return {str(p): digest(p) for p in out.iterdir() if p.is_file()}
  916  
  917  
  918  def cross_transaction(roles, seed, epsilon, index, directory, identity, continuing, sys_path_baseline):
  919      base = roles.share(seed, epsilon).resolve()
  920      checkpoint = Path(directory) / ('cross_' + str(index) + '.completed.json')
  921      inputs = {str(p): digest(p) for p in list((base / 'scoring').iterdir()) + list((base / 'desc').iterdir()) if p.is_file()}
  922      src = roles.seed(seed)
  923      inputs.update({src[k]: digest(src[k]) for k in ('actions', 'windows', 't1')})
  924      expected = dict(identity, base=str(base), seed=seed, epsilon=epsilon, inputs=inputs)
  925      history = Path(directory) / ('cross_' + str(index) + '.attempts')
  926      attempts = sorted(history.glob('*.json'))
  927      attempt = load(attempts[-1]) if attempts else None
  928      if attempt and attempt['identity'] != expected:
  929          raise ValueError('CL168 attempt identity/input digest differs')
  930      if checkpoint.exists():
  931          saved = load(checkpoint)
  932          if not continuing or any(saved.get(k) != v for k, v in identity.items()) or attempt is None or saved['attempt_sha256'] != digest(attempts[-1]):
  933              raise ValueError('cross continuation identity mismatch')
  934          verify_products(saved['products'])
  935          return saved['products']
  936      occupied = [base / name for name in ('staging', 'authorized-out', 'out') if (base / name).exists()]
  937      if occupied:
  938          if not continuing or attempt is None:
  939              raise ValueError('CL168 output has no owned continuation attempt')
  940          try:
  941              products = cross_output_verified(roles, seed, epsilon, base)
  942          except (ValueError, KeyError, FileNotFoundError, json.JSONDecodeError):
  943              archive = base / 'cross_attempt_history' / (str(time.time_ns()) + '-' + uuid.uuid4().hex)
  944              if not archive.resolve().is_relative_to(base) or any(p.is_symlink() or not p.resolve().is_relative_to(base) for p in occupied):
  945                  raise ValueError('CL168 archival target outside this task')
  946              archive.mkdir(parents=True)
  947              atomic_record(archive / 'attempt.json', attempt)
  948              for path in occupied:
  949                  os.rename(path, archive / path.name)
  950          else:
  951              atomic_record(checkpoint, dict(identity, products=products, attempt_sha256=digest(attempts[-1]), adopted=True))
  952              return products
  953      generation = len(attempts) + 1
  954      attempt_path = history / ('%04d.json' % generation)
  955      atomic_record(attempt_path, dict(identity=expected, generation=generation, started=now()))
  956      try:
  957          roles.cross(seed, epsilon)
  958      finally:
  959          sys.path[:] = sys_path_baseline
  960      products = cross_output_verified(roles, seed, epsilon, base)
  961      atomic_record(checkpoint, dict(identity, products=products, attempt_sha256=digest(attempt_path), adopted=False))
  962      return products
  963  
  964  
  965  def run_truth_stage(auth_args, run_dir, journal, create_roles=Roles, worker=child_role, continuing=False, session=None):
  966      """Completed roles are recovered from durable scalar state; an incomplete open is never repeated."""
  967      run_dir = Path(run_dir)
  968      if session is None and not continuing:
  969          run_dir.mkdir(exist_ok=False, parents=False)
  970      elif not run_dir.is_dir():
  971          raise ValueError('continuation run directory missing')
  972      receipts, provenance, stage = [], {}, 'authenticate'
  973      try:
  974          cfg, binding, manifest = authenticated(*auth_args)
  975          if create_roles is Roles:
  976              if run_dir.resolve() != Path(cfg['paths']['run']).resolve() or cfg['split'] != 'dev':
  977                  raise ValueError('unexpected production run path or split')
  978              if Path(sys.executable).resolve() != Path(cfg['launch']['python']).resolve():
  979                  raise ValueError('unexpected production interpreter')
  980              resolved(AN, Path(__file__).with_name('cl286_analysis.py'))
  981          roles = create_roles(cfg, binding)
  982          sys_path_baseline = tuple(sys.path)
  983          identity = dict(freeze_sha256=auth_args[1], bindings_sha256=auth_args[3])
  984          prepared = run_dir / 'prepared.json'
  985          if continuing:
  986              if prepared.exists() and load(prepared) != identity:
  987                  raise ValueError('prepared continuation identity missing or different')
  988              if not prepared.exists():
  989                  no_role_attempt(run_dir, run_identity(auth_args, 'truth_run_01', False))
  990                  roles.prepare()
  991                  roles.late_checks()
  992                  atomic_record(prepared, identity)
  993              reject_incomplete_open(run_dir)
  994              for item in binding['files'].values():
  995                  checked(item['path'], item['sha256'])
  996          else:
  997              roles.prepare()
  998              roles.late_checks()
  999              atomic_record(prepared, identity)
 1000          if shutil.disk_usage(run_dir).free < cfg['free_bytes']:
 1001              raise ValueError('insufficient free space before truth access')
 1002          roster = roles.roster(AN.SEEDS[0])
 1003          db = AN.DayBundle(roles.SI, roles.city, [r['vehicle_day'] for r in roster.values()])
 1004          gate = load(checked(cfg['gate_v']['path'], cfg['gate_v']['sha256']))
 1005          V_ok = gate['passed'] is True and gate['unequal_shards'] == 0
 1006          provenance = dict(binding['files'])
 1007          by_role = {}
 1008          def run(role, seed, eps=None):
 1009              nonlocal stage
 1010              stage = f'{role} {seed} {eps}'
 1011              if shutil.disk_usage(run_dir).free < cfg['free_bytes']:
 1012                  raise ValueError('insufficient free space')
 1013              actual = run_dir / (role + '.actual.json')
 1014              recovered = continuing and actual.exists()
 1015              if recovered:
 1016                  receipt, result = load(actual), None
 1017                  if receipt.get('status') != 'completed' or receipt.get('freeze_sha256') != auth_args[1] or receipt.get('source_sha256') != auth_args[3]:
 1018                      raise ValueError('role is not a completed receipt of this freeze; no automatic reopen: ' + role)
 1019                  reference = load(run_dir / (role + '.result.json'))
 1020                  checked(reference['path'], receipt['resume_result_sha256'])
 1021                  verify_products(receipt.get('products', {}))
 1022              else:
 1023                  if any((run_dir / (role + suffix)).exists() for suffix in ('.opened.json', '.actual.json', '.draft.json')):
 1024                      raise ValueError('existing role evidence forbids an automatic reopen: ' + role)
 1025                  sys.path[:] = sys_path_baseline
 1026                  receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)
 1027                  if receipt['status'] == 'completed' and receipt.get('child_exitcode'):
 1028                      # Recovery reads actual before exchanging the previously published payload.
 1029                      atomic_record(actual, receipt, replace=True)
 1030              receipts.append(receipt)
 1031              if receipt.get('access_uncertain'):
 1032                  receipt.setdefault('freeze_sha256', auth_args[1])
 1033                  receipt.setdefault('source_sha256', auth_args[3])
 1034              if receipt['opens'] or receipt.get('access_uncertain'):
 1035                  acknowledged = run_dir / (role + '.acknowledged.json')
 1036                  if recovered and acknowledged.exists() and not isinstance(journal, FileJournal):
 1037                      receipt['log'] = load(acknowledged)['acknowledgement']
 1038                  else:
 1039                      receipt['log'] = journal(receipt)
 1040                  if receipt['status'] == 'completed':
 1041                      atomic_record(acknowledged, dict(identity, role=role, acknowledgement=receipt['log']))
 1042              if receipt['status'] != 'completed':
 1043                  raise ValueError(receipt.get('error', 'child failed'))
 1044              if recovered:
 1045                  result = recover_role_result(run_dir, receipt, cfg, auth_args)
 1046              by_role[role] = receipt
 1047              return result
 1048          search, shares, extras = {}, {}, {}
 1049          for index, seed in enumerate(AN.SEEDS, 1):
 1050              rows = run('A' + str(index), seed)
 1051              search[seed] = search_summary(roles, seed, rows, db)
 1052          for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
 1053              run('B' + str(index), seed, eps)
 1054              verify_products(by_role['B' + str(index)]['products'])
 1055              run('C' + str(index), seed, eps)
 1056              verify_products(by_role['C' + str(index)]['products'])
 1057              stage = f'CL168 {seed} {eps}'
 1058              base = roles.share(seed, eps)
 1059              products = cross_transaction(roles, seed, eps, index, run_dir, identity, continuing, sys_path_baseline)
 1060              provenance[stage] = products
 1061              for r in ('B', 'C'):
 1062                  provenance[r + str(index)] = by_role[r + str(index)]['products']
 1063          stage = 'authenticated scalar reporting'
 1064          for item in binding['files'].values():
 1065              checked(item['path'], item['sha256'])
 1066          for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
 1067              base = roles.share(seed, eps)
 1068              verify_products(provenance[f'CL168 {seed} {eps}'])
 1069              verify_products(provenance['B' + str(index)])
 1070              rt = list(csv_rows(base / 'out/window_cross.csv'))
 1071              shares[seed, eps] = {'retest': rt, 'windows': csv_rows(base / 'scoring/windows.csv'),
 1072                                   'actions': csv_rows(base / 'scoring/actions.csv')}
 1073              extras[seed, eps] = extra_retest(roles, rt)
 1074          pairs = {pair: list(csv_rows(binding[key])) for key, pair in zip(('p12', 'p13', 'p23'),
 1075                   ((AN.SEEDS[0], AN.SEEDS[1]), (AN.SEEDS[0], AN.SEEDS[2]), (AN.SEEDS[1], AN.SEEDS[2])))}
 1076          report = AN.report_noise_controls(roles.D, roles.ES, db, pairs, shares, search, V_ok, provenance)
 1077          for (s, e), extra in extras.items():
 1078              entry = report['retest'][s][str(e)]
 1079              entry.update(extra)
 1080              t = report['retest'][s]['0.1']['T']['point']
 1081              r = entry['R']['point']
 1082              entry.update({'1−R': None if r is None else 1 - r, 'R−T': None if r is None or t is None else r - t})
 1083          avg = {}
 1084          for m in AN.METHODS:
 1085              avg[m] = {}
 1086              for amp in roles.F.AMPS[m]:
 1087                  group = [search[s][m][str(amp)] for s in AN.SEEDS]
 1088                  avg[m][str(amp)] = {k: point_average([g[k]['point'] for g in group]) for k in ('rho','P','mean','worst','P32')}
 1089                  avg[m][str(amp)]['spearman'] = point_average([g['spearman'] for g in group])
 1090          for e in AN.EPS:
 1091              group = [report['retest'][s][str(e)] for s in AN.SEEDS]
 1092              avg['N2 at ' + str(e)] = {k: point_average([g[k]['point'] for g in group]) for k in ('R','rho_D','native_abs_change')}
 1093              avg['N2 at ' + str(e)].update(headroom_spearman=point_average([g['headroom_spearman'] for g in group]),
 1094                                            same_action=point_average([g['same_action'][2] for g in group]))
 1095          report['three_seed_point_means'] = avg
 1096          report['accesses'] = [{k: v for k, v in r.items() if k != 'last_window'} for r in receipts]
 1097          replace_report(run_dir / 'REPORT_CL286.md', render(report))
 1098          return report
 1099      except BaseException as exc:
 1100          replace_report(run_dir / 'STOP_REPORT_CL286.md', f'# CL286 stop\n\nStage {stage}\n\n{type(exc).__name__}: {exc}\n\n' +
 1101                   json.dumps([{k: r.get(k) for k in ('role','seed','epsilon','opens','gets','closes','status','read_state','error')} for r in receipts], ensure_ascii=False))
 1102          raise
 1103  
 1104  
 1105  def remote_journal(receipt, session):
 1106      return FileJournal(session)(receipt)
 1107  
 1108  
 1109  def main(argv=None):
 1110      ap = argparse.ArgumentParser(description=__doc__)
 1111      for n in ('freeze','freeze-sha','bindings','bindings-sha'):
 1112          ap.add_argument('--' + n, required=True)
 1113      ap.add_argument('--preflight', action='store_true')
 1114      ap.add_argument('--preflight-id')
 1115      ap.add_argument('--run-id')
 1116      ap.add_argument('--continue', dest='continue_id')
 1117      ap.add_argument('--request')
 1118      ap.add_argument('--journal-sha')
 1119      ap.add_argument('--transport-op', choices=('launch', 'poll', 'ack', 'reconcile'))
 1120      ap.add_argument('--request-json')
 1121      args = ap.parse_args(argv)
 1122      auth = (args.freeze, args.freeze_sha, args.bindings, args.bindings_sha)
 1123      from cl286_preflight import assert_clean_environment, run_preflight
 1124      assert_clean_environment()
 1125      cfg, _, _ = authenticated(*auth)
 1126      transport_config(cfg)
 1127      if args.transport_op:
 1128          request = json.loads(base64.b64decode(args.request_json, validate=True))
 1129          print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
 1130          return 0
 1131      run_id = args.continue_id or args.run_id or args.preflight_id or 'truth_run_01'
 1132      try:
 1133          with RunSession(auth, cfg, run_id, args.preflight, bool(args.continue_id), args.request, args.journal_sha) as session:
 1134              journal = FileJournal(session)
 1135              if args.preflight:
 1136                  run_preflight(auth, run_id, destination=session.directory, journal=journal.preflight,
 1137                                continuing=bool(args.continue_id), session=session)
 1138              else:
 1139                  run_truth_stage(auth, session.directory, journal, continuing=bool(args.continue_id), session=session)
 1140          return 0
 1141      except BaseException as exc:
 1142          import traceback
 1143          traceback.print_exc()
 1144          return 75 if getattr(exc, 'training_pause', False) else 1
 1145  
 1146  
 1147  if __name__ == '__main__':
 1148      sys.exit(main())
 1149  
```

## cl286_runtime.py（194 行，SHA-256 d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f）

```python
    1  """File identities, run-scoped bindings and counters for the CL286 truth entry."""
    2  import csv
    3  import hashlib
    4  import importlib.util
    5  import json
    6  import os
    7  import sys
    8  from datetime import datetime
    9  from pathlib import Path
   10  
   11  
   12  def now():
   13      return datetime.now().astimezone().isoformat(timespec='seconds')
   14  
   15  
   16  def digest(path):
   17      h = hashlib.sha256()
   18      with Path(path).open('rb') as stream:
   19          for block in iter(lambda: stream.read(2 ** 20), b''):
   20              h.update(block)
   21      return h.hexdigest()
   22  
   23  
   24  def checked(path, expected):
   25      path = Path(path).resolve(strict=True)
   26      if path.suffix.lower() in ('.h5', '.hdf5') or digest(path) != expected:
   27          raise ValueError(f'identity mismatch or invalid metadata path: {path}')
   28      return path
   29  
   30  
   31  def load(path):
   32      with Path(path).open(encoding='utf-8') as stream:
   33          return json.load(stream)
   34  
   35  
   36  def save_new(path, body):
   37      path = Path(path)
   38      path.parent.mkdir(parents=True, exist_ok=True)
   39      with path.open('x', encoding='utf-8', newline='\n') as stream:
   40          stream.write(body)
   41          stream.flush()
   42          os.fsync(stream.fileno())
   43  
   44  
   45  def write_json(path, value):
   46      save_new(path, json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n')
   47  
   48  
   49  def csv_rows(path):
   50      with Path(path).open(encoding='utf-8', newline='') as stream:
   51          reader = csv.DictReader(stream)
   52          if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
   53              raise ValueError(f'invalid CSV schema at {path}')
   54          yield from reader
   55  
   56  
   57  def load_module(name, path):
   58      spec = importlib.util.spec_from_file_location(name, str(path))
   59      module = importlib.util.module_from_spec(spec)
   60      sys.modules[name] = module
   61      spec.loader.exec_module(module)
   62      return module
   63  
   64  
   65  def authenticated(freeze_path, freeze_sha, bindings_path, bindings_sha, root=None):
   66      """Both digests are supplied independently by the later authorized launch."""
   67      freeze = checked(freeze_path, freeze_sha).read_text(encoding='utf-8')
   68      mark = '\n\u0060\u0060\u0060json\n'
   69      if freeze.count(mark) != 1:
   70          raise ValueError('missing unique signed runtime identity block')
   71      identity = json.loads(freeze.split(mark)[1].split('\n\u0060\u0060\u0060')[0])
   72      root = Path(root) if root else Path(__file__).resolve().parent
   73      checked(root.parent / 'amendment04_deploy.tar', identity['package_sha256'])
   74      manifest = load(checked(root / 'manifest.json', identity['manifest_sha256']))
   75      if not {'cl286_runtime.py', 'cl286_truth.py', 'cl286_analysis.py', 'cl286_roles.py', 'config.json'} <= manifest.keys():
   76          raise ValueError('incomplete deployment manifest')
   77      for name, sha in manifest.items():
   78          if Path(name).is_absolute() or '..' in Path(name).parts:
   79              raise ValueError(f'invalid package member {name}')
   80          checked(root / name, sha)
   81      config = load(root / 'config.json')
   82      bindings = load(checked(bindings_path, bindings_sha))
   83      if bindings['freeze_sha256'] != freeze_sha:
   84          raise ValueError('runtime input bindings do not reference this freeze')
   85      for path, sha in config['dependencies'].items():
   86          checked(path, sha)
   87      for name, sha in config['documents'].items():
   88          checked(root / name, sha)
   89      modules = ['cl286_runtime', 'cl286_analysis', 'cl286_roles', 'cl286_truth']
   90      if 'cl286_preflight' in sys.modules:
   91          modules.append('cl286_preflight')
   92      for name in modules:
   93          module = sys.modules.get(name) or (sys.modules['__main__'] if name == 'cl286_truth' else None)
   94          if module is None:
   95              raise ValueError(f'missing production import {name}')
   96          checked(module.__file__, manifest[name + '.py'])
   97          if root.resolve() == Path(__file__).resolve().parent:
   98              resolved(module, root / (name + '.py'))
   99      return config, bindings, manifest
  100  
  101  
  102  def resolved(module, expected):
  103      if Path(module.__file__).resolve() != Path(expected).resolve():
  104          raise ValueError(f'{module.__name__}: resolved import differs from {expected}')
  105  
  106  
  107  def checked_spec(wrapper, spec, path):
  108      parts = spec.split('::')
  109      listing, entry = parts[-2:]
  110      with open(listing, encoding='utf-8') as stream:
  111          count = sum(line[65:].strip().lstrip('*') == entry for line in stream)
  112      if count != 1:
  113          raise ValueError(f'{listing}: expected one entry for {entry}, found {count}')
  114      expected, _ = wrapper.resolve_expected(spec)
  115      return checked(path, expected)
  116  
  117  
  118  class Access:
  119      """One counted open per role. The H5 constructor does the original split/unlock check."""
  120      def __init__(self, factory, receipt, expected_ids, h5_sha=None, opened_path=None):
  121          self.factory = factory
  122          self.record = receipt
  123          self.expected = set(expected_ids)
  124          self.seen = set()
  125          self.underlying = None
  126          self.h5_sha = h5_sha
  127          self.opened_path = Path(opened_path) if opened_path else None
  128  
  129      def mark_opened(self):
  130          self.record['opened_at'] = now()
  131          if self.opened_path is not None:
  132              write_json(self.opened_path, {k: self.record.get(k) for k in
  133                         ('opens', 'opened_at', 'role', 'seed', 'epsilon', 'planned_windows')})
  134  
  135      def acquire(self, *args):
  136          if self.record['opens'] or self.underlying is not None:
  137              raise ValueError('second open in one role')
  138          # Retain the handle if the bound constructor fails while mapping cache keys after opening.
  139          instance = self.factory.__new__(self.factory)
  140          try:
  141              self.factory.__init__(instance, *args)
  142          except BaseException:
  143              if getattr(instance, 'f', None) is not None:
  144                  self.underlying = instance
  145                  self.record['opens'] += 1
  146                  self.record['truth_gate'] = getattr(instance, 'gate', None)
  147                  self.mark_opened()
  148              raise
  149          self.underlying = instance
  150          self.record['opens'] += 1
  151          self.gate = self.underlying.gate
  152          self.record['truth_gate'] = self.gate
  153          self.mark_opened()
  154          if self.h5_sha:
  155              observed = self.identity()
  156              self.record['observed_h5_sha256'] = observed
  157              if observed != self.h5_sha:
  158                  raise ValueError('first-open H5 identity mismatch')
  159          return self
  160  
  161      def identity(self):
  162          if hasattr(self.underlying, 'synthetic_identity'):
  163              return self.underlying.synthetic_identity()
  164          fd = self.underlying.f.id.get_vfd_handle()
  165          size = os.fstat(fd).st_size
  166          h = hashlib.sha256()
  167          offset = 0
  168          while offset < size:
  169              data = os.pread(fd, min(8 << 20, size - offset), offset)
  170              if not data:
  171                  raise ValueError('short read of first opened H5')
  172              h.update(data)
  173              offset += len(data)
  174          return h.hexdigest()
  175  
  176      def get(self, wid):
  177          if wid in self.seen or wid not in self.expected:
  178              raise ValueError(f'duplicate or unexpected get {wid}')
  179          self.record['last_window'] = wid
  180          self.record['gets'] += 1
  181          gtmask = self.underlying.get(wid)
  182          self.seen.add(wid)
  183          return gtmask
  184  
  185      def finish(self):
  186          if self.record['opens'] != 1 or self.seen != self.expected:
  187              raise ValueError('incomplete truth window coverage')
  188  
  189      def close(self):
  190          self.record['unique_windows'] = len(self.seen)
  191          if self.underlying is not None:
  192              self.underlying.f.close()
  193              self.record['closes'] += 1
  194  
```

## cl286_controller.py（655 行，SHA-256 c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af）

```python
    1  """Desktop owner of the access log and local report for a separately dispatched truth run."""
    2  import argparse
    3  import contextlib
    4  import ctypes
    5  import hashlib
    6  import json
    7  import math
    8  import os
    9  import re
   10  import shlex
   11  import subprocess
   12  import sys
   13  import time
   14  import threading
   15  import base64
   16  import uuid
   17  from pathlib import Path
   18  
   19  from cl286_runtime import checked, digest, now, save_new, load, write_json
   20  
   21  
   22  @contextlib.contextmanager
   23  def exclusive_writer(path):
   24      import msvcrt
   25      from ctypes import wintypes
   26      kernel = ctypes.WinDLL('kernel32', use_last_error=True)
   27      open_file = kernel.CreateFileW
   28      open_file.argtypes = (wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
   29                            wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE)
   30      open_file.restype = wintypes.HANDLE
   31      for retry in range(20):
   32          handle = open_file(str(path), 0xC0000000, 1, None, 3, 0x80, None)
   33          if handle != ctypes.c_void_p(-1).value:
   34              break
   35          error = ctypes.get_last_error()
   36          if error != 32 or retry == 19:
   37              raise ctypes.WinError(error)
   38          time.sleep(0.1)
   39      fd = msvcrt.open_osfhandle(handle, os.O_BINARY | os.O_RDWR)
   40      with os.fdopen(fd, 'r+b') as stream:
   41          yield stream
   42  
   43  
   44  def last_number(data):
   45      hits = re.findall(r'^##\s*第\s*(\d+)\s*条', data.decode('utf-8-sig'), re.M)
   46      if not hits:
   47          raise ValueError('access log has no numbered entries')
   48      return int(hits[-1])
   49  
   50  
   51  def receipt_entry(previous, number, receipt, local_time=None):
   52      before = hashlib.sha256(previous).hexdigest()
   53      key = f"CL286-amendment04/{receipt['freeze_sha256']}/{receipt['role']}"
   54      return (f"\n## 第 {number} 条（CL286 修订 04，{receipt['role']}，{receipt['seed']}）\n\n"
   55              f"{key}\n\n上条 {number-1}，追加前 SHA-256 {before}。\n\n"
   56              + (f'控制端追加时间：{local_time}\n\n' if local_time else '')
   57              + receipt_text(receipt) + '\n\nJSON 回执原文：\n'
   58              + json.dumps(receipt, ensure_ascii=False, sort_keys=True) + '\n').encode('utf-8')
   59  
   60  
   61  def existing_receipt(previous, receipt):
   62      key = f"CL286-amendment04/{receipt['freeze_sha256']}/{receipt['role']}".encode()
   63      if key not in previous:
   64          return None
   65      starts = list(re.finditer(r'\n##[ \t]*第[ \t]*([0-9]+)[ \t]*条'.encode('utf-8'), previous))
   66      matches = []
   67      for index, match in enumerate(starts):
   68          begin = match.start()
   69          end = starts[index + 1].start() if index + 1 < len(starts) else len(previous)
   70          section = previous[begin:end]
   71          if b'\n' + key + b'\n' not in section:
   72              continue
   73          text = section.decode('utf-8')
   74          times = re.findall(r'^控制端追加时间：(.+)$', text, re.M)
   75          if len(times) != 1 or section != receipt_entry(previous[:begin], int(match[1]), receipt, times[0]):
   76              raise ValueError('same receipt key has different authoritative content')
   77          matches.append(dict(role=receipt['role'], number=int(match[1]),
   78                              before_sha256=hashlib.sha256(previous[:begin]).hexdigest(),
   79                              after_sha256=hashlib.sha256(previous[:end]).hexdigest(), local_time=times[0]))
   80      if len(matches) != 1:
   81          raise ValueError('ambiguous or incomplete authoritative receipt key')
   82      return matches[0]
   83  
   84  
   85  def pending_directory(path):
   86      """One task-owned pending directory per canonical log path; no creation on inspection."""
   87      task = Path(__file__).resolve().parent.parent
   88      canonical = os.path.normcase(str(Path(path).resolve()))
   89      key = hashlib.sha256(canonical.encode('utf-8')).hexdigest()[:16]
   90      target = task / 'access_log_pending' / key
   91      if not target.resolve().is_relative_to(task):
   92          raise ValueError('pending journal directory outside this task')
   93      return target
   94  
   95  
   96  def append_receipt(path, receipt, idempotent=False, existing_ack=None):
   97      with exclusive_writer(path) as stream:
   98          previous = recover_pending_append(path, stream)
   99          before = hashlib.sha256(previous).hexdigest()
  100          number = last_number(previous) + 1
  101          key = f"CL286-amendment04/{receipt['freeze_sha256']}/{receipt['role']}"
  102          if key.encode() in previous:
  103              if not idempotent:
  104                  raise ValueError(f'duplicate access receipt {key}')
  105              found = existing_receipt(previous, receipt)
  106              if existing_ack is not None and existing_ack != found:
  107                  raise ValueError('remote acknowledgement differs from authoritative entry')
  108              return found
  109          if existing_ack is not None:
  110              raise ValueError('remote acknowledgement has no matching authoritative entry')
  111          local_time = now()
  112          entry = receipt_entry(previous, number, receipt, local_time if idempotent else None)
  113          pending = dict(original_length=len(previous), original_sha256=before, number=number,
  114                         local_time=local_time, entry_base64=base64.b64encode(entry).decode('ascii'),
  115                         entry_sha256=hashlib.sha256(entry).hexdigest())
  116          durable_local_record(pending_directory(path) / ('%06d.json' % number), pending)
  117          stream.seek(len(previous))
  118          stream.write(entry)
  119          stream.flush()
  120          os.fsync(stream.fileno())
  121          return {'role': receipt['role'], 'number': number, 'before_sha256': before,
  122                  'after_sha256': hashlib.sha256(previous + entry).hexdigest(), 'local_time': local_time}
  123  
  124  
  125  def durable_local_record(path, value):
  126      """Publish an immutable fsynced transaction before touching the authoritative tail."""
  127      path = Path(path)
  128      allowed = Path(__file__).resolve().parent.parent / 'access_log_pending'
  129      if not path.resolve().is_relative_to(allowed.resolve()):
  130          raise ValueError('pending record outside task access_log_pending')
  131      body = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')
  132      path.parent.mkdir(parents=True, exist_ok=True)
  133      temporary = path.with_name('.' + path.name + '.' + uuid.uuid4().hex + '.tmp')
  134      try:
  135          with temporary.open('xb') as stream:
  136              stream.write(body)
  137              stream.flush()
  138              os.fsync(stream.fileno())
  139          if path.exists():
  140              if path.read_bytes() != body:
  141                  raise ValueError('conflicting pending journal transaction')
  142          elif os.name == 'nt':
  143              kernel = ctypes.WinDLL('kernel32', use_last_error=True)
  144              move = kernel.MoveFileExW
  145              move.argtypes = (ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint32)
  146              move.restype = ctypes.c_int
  147              if not move(str(temporary), str(path), 8):  # WRITE_THROUGH; never replace an existing record
  148                  raise ctypes.WinError(ctypes.get_last_error())
  149          else:
  150              os.link(temporary, path)
  151              descriptor = os.open(str(path.parent), os.O_RDONLY | os.O_DIRECTORY)
  152              try:
  153                  os.fsync(descriptor)
  154              finally:
  155                  os.close(descriptor)
  156          with path.open('r+b') as stream:
  157              os.fsync(stream.fileno())
  158      finally:
  159          temporary.unlink(missing_ok=True)
  160  
  161  
  162  def recover_pending_append(path, stream):
  163      """Called with the native writer lock; only a uniquely proved missing suffix is appended."""
  164      stream.seek(0)
  165      data = stream.read()
  166      folder = pending_directory(path)
  167      for record in sorted(folder.glob('*.json')):
  168          pending = load(record)
  169          offset = pending['original_length']
  170          entry = base64.b64decode(pending['entry_base64'], validate=True)
  171          if (type(offset) is not int or offset < 0 or offset > len(data) or
  172                  hashlib.sha256(data[:offset]).hexdigest() != pending['original_sha256'] or
  173                  hashlib.sha256(entry).hexdigest() != pending['entry_sha256'] or
  174                  record.name != '%06d.json' % pending['number'] or
  175                  last_number(data[:offset]) + 1 != pending['number']):
  176              raise ValueError('pending journal prefix/identity conflict; no bytes changed')
  177          tail = data[offset:offset + len(entry)]
  178          if not entry.startswith(tail):
  179              raise ValueError('pending journal tail conflict; no bytes changed')
  180          if len(tail) < len(entry):
  181              stream.seek(len(data))
  182              stream.write(entry[len(tail):])
  183              stream.flush()
  184              os.fsync(stream.fileno())
  185              data += entry[len(tail):]
  186      return data
  187  
  188  
  189  def receipt_text(r):
  190      role = r['role']
  191      kind = 'N1+N1b 四幅度共读' if role.startswith('A') else ('N2 打分' if role.startswith('B') else 'N2 描述')
  192      if not role.startswith('A'):
  193          kind += f"（ε = {r.get('epsilon')} m，幅度序号 {r.get('epsilon_index')}）"
  194      purpose = 'N1/N1b 打分' if role.startswith('A') else ('N2 相对自身 S0′ 打分' if role.startswith('B') else 'CL152 完整描述表')
  195      j = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True)
  196      authorities = '\n'.join(f"- {x['name']}：{x['path']}；SHA-256 {x['sha256']}；签署时间 {x.get('signed_at', '见所引文件')}" for x in r.get('authorities', []))
  197      return '\n'.join([
  198          f"范围：{kind}。用途：{purpose}；解锁用途 scoring。",
  199          '依据：\n' + authorities,
  200          f"- 修订 04 冻结：{r.get('freeze_path')}；SHA-256 {r.get('freeze_sha256')}；签署时间 {r.get('freeze_signed_at')}。",
  201          f"读取路径：241，{r.get('driver_path')}；驱动 SHA-256 {r.get('driver_sha256')}。",
  202          f"H5Truth({r.get('split')!r}, {r.get('h5_path')!r}, {r.get('cache')!r}, 'scoring', unlock)。",
  203          f"unlock：{r.get('unlock')}；SHA-256 {r.get('unlock_sha256')}。check_split 返回：{j(r.get('truth_gate'))}。",
  204          f"H5 期望 SHA-256：{r.get('expected_h5_sha256')}；实测：{r.get('observed_h5_sha256', '本角色不重复核验；以 A1 为准或尚未取得')}。",
  205          f"本角色输入路径与 SHA：{j(r.get('inputs', {}))}；绑定文件 SHA-256 {r.get('source_sha256')}。",
  206          '读取对象：ego 的 center_gt_trajs 与 center_gt_trajs_mask；坐标与逐帧误差向量仅在内存。',
  207          f"计划打开 1 次、逐窗 get 一次，共 {r.get('planned_windows')} 窗；实际打开 {r.get('opens')} 次、尝试 get {r.get('gets')} 次、成功唯一窗口 {r.get('unique_windows')}、关闭 {r.get('closes')} 次。",
  208          '产物：' + (('约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：' + (str(r['raw_gains']['path']) + '；字节数：' + str(r['raw_gains']['bytes']) + '；SHA-256：' + str(r['raw_gains']['sha256']) if r.get('raw_gains', {}).get('status') == 'written' else ('未尝试（角色未完成或约简结果未落盘）' if 'raw_gains' not in r else '未写成；原因：' + str(r['raw_gains'].get('reason', '未记录'))))) if role.startswith('A') else j(r.get('products', {}))),
  209          f"产物处置：{r.get('product_disposition', '未生成或待核')}；清点错误：{r.get('product_inventory_error', '无')}。",
  210          f"开始：{r.get('start')}；结束：{r.get('end')}；服务器时钟并注明时区：{r.get('clock')}。",
  211          f"状态：{r.get('status')}；错误：{r.get('error', '无')}；读取状态：{r.get('read_state', '见实际计数')}。",
  212          '其余数据集未访问。追加时汇总尚未查看。'])
  213  
  214  
  215  def desktop_environment(cfg):
  216      desk = cfg['desktop']
  217      py, ssh = (Path(desk[k]) for k in ('python', 'ssh'))
  218      if not py.is_absolute() or not ssh.is_absolute() or not ssh.is_file():
  219          raise ValueError('configured desktop python/ssh must be absolute existing executables')
  220      if os.path.normcase(str(Path(sys.executable).resolve())) != os.path.normcase(str(py.resolve())):
  221          raise ValueError('sys.executable differs from configured desktop python')
  222      if not os.access(ssh, os.X_OK):
  223          raise ValueError('configured ssh is not executable')
  224      return [str(ssh), '-T', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
  225              '-o', 'PreferredAuthentications=publickey', '-o', 'ConnectTimeout=30',
  226              '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=6', desk['target']]
  227  
  228  
  229  def stream_command(argv, evidence, label, on_line=None):
  230      """Drain both pipes concurrently; retain stderr even when the protocol callback fails."""
  231      stderr_path = evidence / (label + '.stderr.txt')
  232      errors, lines = [], []
  233      with stderr_path.open('x', encoding='utf-8', newline='\n') as errfile:
  234          with subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
  235                                text=True, encoding='utf-8', errors='replace') as child:
  236              def drain():
  237                  try:
  238                      for line in child.stderr:
  239                          try:
  240                              errfile.write(line)
  241                              errfile.flush()
  242                              sys.stderr.write(line)
  243                              sys.stderr.flush()
  244                          except (OSError, UnicodeError) as exc:
  245                              if not errors:
  246                                  errors.append(str(exc))
  247                              # Keep draining on disk/display failure so the child cannot block on this pipe.
  248                  except BaseException as exc:
  249                      errors.append(str(exc))
  250              thread = threading.Thread(target=drain, daemon=True)
  251              thread.start()
  252              error = None
  253              try:
  254                  for line in child.stdout:
  255                      lines.append(line)
  256                      if on_line:
  257                          reply = on_line(line)
  258                          if reply is not None:
  259                              child.stdin.write(json.dumps(reply, ensure_ascii=True) + '\n')
  260                              child.stdin.flush()
  261              except BaseException as exc:
  262                  error = f'{type(exc).__name__}: {exc}'
  263                  child.terminate()
  264              finally:
  265                  child.stdin.close()
  266                  rc = child.wait()
  267                  thread.join()
  268                  errfile.flush()
  269                  os.fsync(errfile.fileno())
  270          write_json(evidence / (label + '.exit.json'), dict(rc=rc, callback_error=error,
  271                     stderr_errors=errors, stderr_path=str(stderr_path), at=now()))
  272      if error or errors:
  273          raise ValueError(error or '; '.join(errors))
  274      return rc, ''.join(lines)
  275  
  276  
  277  def fetch_reports(ssh, remote_py, remote_dir, evidence, preflight=False, runner=stream_command):
  278      names = ['PREFLIGHT_REPORT_CL286.md'] if preflight else ['REPORT_CL286.md', 'STOP_REPORT_CL286.md']
  279      script = ("import pathlib,subprocess,json,base64,sys; root=pathlib.Path(sys.argv[1]); out=[]\n"
  280                "for name in sys.argv[2:]:\n"
  281                " p=root/name\n"
  282                " if p.is_file():\n"
  283                "  sha=subprocess.check_output(['sha256sum','--',str(p)],text=True).split()[0]\n"
  284                "  out.append(dict(name=name,sha256=sha,body=base64.b64encode(p.read_bytes()).decode('ascii')))\n"
  285                "print('CL286_FILES '+json.dumps(out))")
  286      rc, output = runner(ssh + [shlex.join([remote_py, '-B', '-c', script, remote_dir] + names)], evidence, 'fetch')
  287      records = [json.loads(l[len('CL286_FILES '):]) for l in output.splitlines() if l.startswith('CL286_FILES ')]
  288      if rc or len(records) != 1:
  289          raise ValueError(f'report fetch failed: rc={rc}, records={len(records)}')
  290      fetched = {}
  291      for item in records[0]:
  292          if item['name'] not in names or item['name'] in fetched:
  293              raise ValueError('invalid or duplicate report name')
  294          body = base64.b64decode(item['body'], validate=True)
  295          if hashlib.sha256(body).hexdigest() != item['sha256']:
  296              raise ValueError('remote sha256sum / local report mismatch')
  297          if item['name'] == 'REPORT_CL286.md':
  298              decoded = body.decode('utf-8')
  299              marker = '\n```json\n'
  300              if decoded.count(marker) != 1 or not decoded.endswith('```\n'):
  301                  raise ValueError('incomplete success report; retained remote, not published')
  302              report = json.loads(decoded.split(marker)[1].rsplit('\n```',1)[0])
  303              if len(report['accesses']) != 15 or any(r['status'] != 'completed' for r in report['accesses']):
  304                  raise ValueError('success report lacks 15 completed role receipts')
  305          save_new(evidence / item['name'], body.decode('utf-8'))
  306          if digest(evidence / item['name']) != item['sha256']:
  307              raise ValueError('saved report SHA differs')
  308          fetched[item['name']] = item['sha256']
  309      write_json(evidence / 'fetched.json', dict(files=fetched, absent=[n for n in names if n not in fetched], at=now()))
  310      return fetched
  311  
  312  
  313  def append_success(path, body):
  314      sha = hashlib.sha256(body).hexdigest()
  315      marker = ('\n<!-- CL286 amendment04 report ' + sha + ' -->\n').encode()
  316      section = marker + body + b'\n<!-- /CL286 amendment04 report -->\n'
  317      with exclusive_writer(path) as stream:
  318          prior = stream.read()
  319          if section in prior:
  320              return False
  321          if marker in prior:
  322              raise ValueError('partial prior report append; reconcile without rerunning truth')
  323          if b'<!-- CL286 amendment04 report ' in prior:
  324              raise ValueError('a different amendment04 success section already exists; reconcile without append')
  325          stream.write(section)
  326          stream.flush()
  327          os.fsync(stream.fileno())
  328      return True
  329  
  330  
  331  def inspect_journal(path, data=None, recover=False):
  332      """Read-only by default; only truth controllers explicitly request recovery."""
  333      if recover:
  334          with exclusive_writer(path) as stream:
  335              data = recover_pending_append(path, stream)
  336      else:
  337          data = Path(path).read_bytes() if data is None else data
  338          for record in sorted(pending_directory(path).glob('*.json')):
  339              pending = load(record)
  340              offset = pending['original_length']
  341              entry = base64.b64decode(pending['entry_base64'], validate=True)
  342              if (type(offset) is not int or offset < 0 or offset > len(data) or
  343                      hashlib.sha256(data[:offset]).hexdigest() != pending['original_sha256'] or
  344                      hashlib.sha256(entry).hexdigest() != pending['entry_sha256'] or
  345                      data[offset:offset + len(entry)] != entry):
  346                  raise ValueError('有未完成的日志追加，须先做真值阶段的对账')
  347      return dict(last=last_number(data), sha256=hashlib.sha256(data).hexdigest(), at=now())
  348  
  349  
  350  @contextlib.contextmanager
  351  def preflight_log_guard(path, evidence):
  352      """Pin raw preflight-entry bytes before any checks, including malformed UTF-8 tails."""
  353      body = Path(path).read_bytes()
  354      initial = dict(sha256=hashlib.sha256(body).hexdigest(), bytes=len(body), at=now())
  355      try:
  356          initial['last'] = last_number(body)
  357      except (UnicodeError, ValueError):
  358          initial['last'] = None
  359      write_json(Path(evidence) / 'access_start.json', initial)
  360      try:
  361          yield initial, body
  362      finally:
  363          final = Path(path).read_bytes()
  364          record = dict(sha256=hashlib.sha256(final).hexdigest(), bytes=len(final), at=now())
  365          write_json(Path(evidence) / 'access_end.json', record)
  366          if record['sha256'] != initial['sha256']:
  367              raise ValueError('preflight changed authoritative access log')
  368          if initial.get('pending_checked'):
  369              inspect_journal(path, data=final)
  370  
  371  
  372  def local_record(path, value):
  373      body = (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
  374      path = Path(path)
  375      if path.exists():
  376          if path.read_bytes() != body:
  377              raise ValueError('conflicting local evidence: ' + str(path))
  378          return
  379      path.parent.mkdir(parents=True, exist_ok=True)
  380      with path.open('xb') as stream:
  381          stream.write(body)
  382          stream.flush()
  383          os.fsync(stream.fileno())
  384  
  385  
  386  def short_command(argv, evidence, label):
  387      """Each SSH call has a bounded lifetime. A timeout never signals the remote run."""
  388      try:
  389          result = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
  390          out, err, rc = result.stdout, result.stderr, result.returncode
  391          error = None
  392      except subprocess.TimeoutExpired as exc:
  393          out, err, rc = exc.stdout or b'', exc.stderr or b'', None
  394          error = 'SSH short-connection timeout'
  395      for suffix, data in (('stdout.txt', out), ('stderr.txt', err)):
  396          with (Path(evidence) / (label + '.' + suffix)).open('xb') as stream:
  397              stream.write(data)
  398              stream.flush()
  399              os.fsync(stream.fileno())
  400      write_json(Path(evidence) / (label + '.exit.json'), dict(at=now(), rc=rc, error=error))
  401      if rc is None or rc == 255:
  402          raise ConnectionError(error or 'SSH connection failed: ' + err.decode('utf-8', 'replace'))
  403      return rc, out.decode('utf-8', 'strict')
  404  
  405  
  406  def bounded_evidence(task, run_id, stamp, preflight, reconnect):
  407      """Retain existing names unless their longest generated descendant exceeds 240."""
  408      base = task / 'preflight_runs' / run_id if preflight else task / 'truth_run_01'
  409      evidence = base / 'controller_sessions' / stamp if reconnect else base
  410      # 24 counter characters, underscore, longest known label, longest result filename.
  411      suffix = '/connections/' + '0' * 24 + '_nvidia-smi/connection_failure.json'
  412      if len(str(evidence)) + len(suffix) > 240:
  413          if preflight:
  414              base = task / 'preflight_runs' / ('r-' + hashlib.sha256(run_id.encode()).hexdigest()[:32])
  415          evidence = base / 'controller_sessions' / ('s-' + hashlib.sha256(stamp.encode()).hexdigest()[:32]) if reconnect else base
  416      if len(str(evidence)) + len(suffix) > 240:
  417          raise ValueError('task root leaves insufficient room for bounded controller paths')
  418      return evidence
  419  
  420  
  421  class ShortConnections:
  422      def __init__(self, ssh, py, package, auth, evidence, transport):
  423          self.ssh, self.py, self.package, self.auth = ssh, py, package, auth
  424          self.evidence, self.transport, self.counter = Path(evidence), transport, 0
  425  
  426      def call(self, argv, label):
  427          self.counter += 1
  428          if label not in ('nvidia-smi', 'launch', 'poll', 'reconcile', 'ack', 'fetch'):
  429              raise ValueError('unbounded connection label')
  430          number = '%06d' % self.counter
  431          if len(number) > 24:
  432              number = hashlib.sha256(number.encode()).hexdigest()[:24]
  433          folder = self.evidence / 'connections' / (number + '_' + label)
  434          folder.mkdir(parents=True)
  435          try:
  436              result = short_command(argv, folder, label)
  437              self.last_stderr = (folder / (label + '.stderr.txt')).read_text(encoding='utf-8', errors='replace')
  438              return result
  439          except ConnectionError as exc:
  440              write_json(folder / 'connection_failure.json', dict(at=now(), error=str(exc), remote_stopped=False,
  441                         reconnect_seconds=self.transport['reconnect_seconds']))
  442              raise
  443  
  444      def connected(self, argv, label):
  445          while True:
  446              try:
  447                  return self.call(argv, label)
  448              except ConnectionError:
  449                  time.sleep(self.transport['reconnect_seconds'])
  450  
  451      def rpc(self, operation, request, reconnect=True):
  452          payload = base64.b64encode(json.dumps(request, ensure_ascii=True).encode()).decode()
  453          argv = [self.py, '-B', self.package + '/cl286_truth.py']
  454          for name, value in zip(('freeze', 'freeze-sha', 'bindings', 'bindings-sha'), self.auth):
  455              argv += ['--' + name, value]
  456          argv += ['--transport-op', operation, '--request-json', payload]
  457          call = self.connected if reconnect else self.call
  458          rc, output = call(self.ssh + [shlex.join(argv)], operation)
  459          rows = [json.loads(line[len('CL286_RPC '):]) for line in output.splitlines() if line.startswith('CL286_RPC ')]
  460          if rc or len(rows) != 1:
  461              raise ValueError('remote ' + operation + ' failed: rc=' + str(rc) + '; ' + output[-1000:] + self.last_stderr[-3000:])
  462          return rows[0]
  463  
  464  
  465  def acknowledge_snapshot(snapshot, connection, identity, log, initial_sha, desktop, evidence):
  466      roles = ['A1', 'A2', 'A3'] + [r + str(i) for i in range(1, 7) for r in ('B', 'C')]
  467      for index, item in enumerate(snapshot['receipts'], 1):
  468          envelope = item['receipt']
  469          if any(envelope.get(k) != v for k, v in identity.items()):
  470              raise ValueError('receipt belongs to another run/freeze/binding')
  471          role = 'PREFLIGHT' if identity['mode'] == 'preflight' else roles[index - 1] if index <= 15 else None
  472          if envelope['sequence'] != index or envelope['role'] != role or item['stem'] != '%03d_%s' % (index, role):
  473              raise ValueError('receipt sequence/role differs')
  474          payload = envelope['payload']
  475          raw = (json.dumps(payload, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
  476          if hashlib.sha256(raw).hexdigest() != envelope['payload_sha256']:
  477              raise ValueError('receipt payload digest differs')
  478          remote_ack = item['ack']
  479          keys = ('run_id', 'freeze_sha256', 'bindings_sha256', 'mode', 'sequence', 'role', 'payload_sha256')
  480          if remote_ack is not None and any(remote_ack.get(k) != envelope[k] for k in keys):
  481              raise ValueError('persisted remote acknowledgement identity differs')
  482          old_ack = remote_ack['acknowledgement'] if remote_ack is not None else None
  483          if identity['mode'] == 'preflight':
  484              current = inspect_journal(log)
  485              if current['sha256'] != initial_sha or payload.get('id') != identity['run_id']:
  486                  raise ValueError('preflight journal changed or receipt id differs')
  487              ack = old_ack or dict(id=payload['id'], nonce=payload['nonce'], desktop_sha256=digest(desktop),
  488                                    desktop_checks_passed=True, **current)
  489              if (ack.get('id'), ack.get('nonce'), ack.get('sha256')) != (payload['id'], payload['nonce'], initial_sha):
  490                  raise ValueError('persisted preflight acknowledgement differs')
  491              local_record(Path(evidence) / 'preflight_ack.json', ack)
  492          else:
  493              if payload.get('freeze_sha256') != identity['freeze_sha256'] or payload.get('source_sha256') != identity['bindings_sha256']:
  494                  raise ValueError('access payload is not from this freeze/binding')
  495              ack = append_receipt(log, payload, idempotent=True, existing_ack=old_ack)
  496              local_record(Path(evidence) / (role + '.json'), ack)
  497          response = dict((k, envelope[k]) for k in keys)
  498          response['acknowledgement'] = ack
  499          proof = Path(evidence) / (item['stem'] + '.ack_confirmed.json')
  500          if remote_ack == response and proof.exists():
  501              if load(proof)['ack'] != response:
  502                  raise ValueError('local acknowledgement proof differs')
  503              continue
  504          actual = connection.rpc('ack', dict(identity, stem=item['stem'], ack=response))
  505          body = (json.dumps(response, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
  506          if actual.get('ack') != response or actual.get('sha256') != hashlib.sha256(body).hexdigest():
  507              raise ValueError('acknowledgement was not durably confirmed')
  508          local_record(Path(evidence) / (item['stem'] + '.ack_confirmed.json'), dict(ack=response, sha256=actual['sha256']))
  509  
  510  
  511  def main(argv=None):
  512      ap = argparse.ArgumentParser()
  513      ap.add_argument('--freeze-sha', required=True)
  514      ap.add_argument('--bindings-sha', required=True)
  515      ap.add_argument('--remote-bindings', required=True)
  516      ap.add_argument('--preflight', action='store_true')
  517      action = ap.add_mutually_exclusive_group()
  518      action.add_argument('--attach')
  519      action.add_argument('--continue', dest='continue_id', help='truth continuation requires prior independent review')
  520      a = ap.parse_args(argv)
  521      task = Path(__file__).resolve().parent.parent
  522      cfg = load(Path(__file__).with_name('config.json'))
  523      ssh = desktop_environment(cfg)
  524      transport = cfg['transport']
  525      if set(transport) != {'poll_seconds', 'reconnect_seconds', 'ack_wait_hours', 'heartbeat_seconds'} or any(
  526              type(value) not in (int, float) or not math.isfinite(value) or value <= 0 for value in transport.values()):
  527          raise ValueError('invalid transport configuration')
  528      for name in ('PYTHONPATH', 'CL286_TRACE'):
  529          if os.environ.get(name):
  530              raise ValueError('test environment forbidden: ' + name)
  531      if 'sitecustomize' in sys.modules:
  532          raise ValueError('sitecustomize is forbidden')
  533      freeze = checked(task / 'CODE_FREEZE_CL286_AMENDMENT_04.md', a.freeze_sha)
  534      identity = json.loads(freeze.read_text(encoding='utf-8').split('\n\u0060\u0060\u0060json\n')[1].split('\n\u0060\u0060\u0060')[0])
  535      pkg_local = Path(__file__).resolve().parent
  536      manifest = load(checked(pkg_local / 'manifest.json', identity['manifest_sha256']))
  537      for name in ('cl286_controller.py', 'cl286_runtime.py', 'config.json'):
  538          checked(pkg_local / name, manifest[name])
  539      if not re.fullmatch('[0-9a-f]{64}', a.bindings_sha):
  540          raise ValueError('invalid dispatch binding digest')
  541      work = cfg['launch']['work']
  542      pkg = work + '/amendment04'
  543      py = cfg['launch']['python']
  544      log = task.parent / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'
  545      stamp = time.strftime('%Y%m%dT%H%M%S') + '-' + str(time.time_ns())
  546      reconnect_id = a.attach or a.continue_id
  547      if reconnect_id:
  548          if not re.fullmatch('[A-Za-z0-9_-]+', reconnect_id):
  549              raise ValueError('invalid attach/continue run id')
  550          a.preflight = a.preflight or reconnect_id != 'truth_run_01'
  551      run_id = reconnect_id or (stamp if a.preflight else 'truth_run_01')
  552      evidence = bounded_evidence(task, run_id, stamp, a.preflight, bool(reconnect_id))
  553      evidence.mkdir(parents=True, exist_ok=False)
  554      checked(pkg_local / 'cl286_preflight.py', manifest['cl286_preflight.py'])
  555      from cl286_preflight import desktop_checks
  556      with (preflight_log_guard(log, evidence) if a.preflight else contextlib.nullcontext()) as entry_snapshot:
  557          try:
  558              write_json(evidence / 'desktop.json', desktop_checks(cfg, evidence, log, task / 'REPORT_CL286.md',
  559                                                                 query_power=a.preflight))
  560              if a.preflight:
  561                  initial, original_bytes = entry_snapshot
  562                  inspect_journal(log, data=original_bytes)
  563                  initial['pending_checked'] = True
  564          except BaseException as exc:
  565              write_json(evidence / 'desktop_failure.json', dict(passed=False, error=str(exc), at=now()))
  566              if a.preflight:
  567                  save_new(evidence / 'PREFLIGHT_REPORT_CL286.md', '# Preflight stopped on desktop\n\n' + str(exc) +
  568                           '\n\nRemote preflight not launched. Development H5 opens/gets: 0.\n')
  569              raise
  570          if not a.preflight:
  571              initial = inspect_journal(log, recover=True)
  572              write_json(evidence / 'access_start.json', initial)
  573          auth = (work + '/' + freeze.name, a.freeze_sha, a.remote_bindings, a.bindings_sha)
  574          connection = ShortConnections(ssh, py, pkg, auth, evidence, transport)
  575          rc, gpu = connection.connected(ssh + ['nvidia-smi'], 'nvidia-smi')
  576          save_new(evidence / 'gpu.txt', gpu)
  577          if rc:
  578              raise ValueError(f'nvidia-smi rc={rc}')
  579          identity = dict(run_id=run_id, freeze_sha256=a.freeze_sha, bindings_sha256=a.bindings_sha,
  580                          mode='preflight' if a.preflight else 'truth')
  581          remote_dir = work + ('/preflight_runs/' + run_id if a.preflight else '/truth_run_01')
  582          write_json(evidence / 'controller_session.json', dict(identity, at=now(), action='attach' if a.attach else 'continue' if a.continue_id else 'launch'))
  583          request = dict(identity, request=uuid.uuid4().hex, journal_sha256=initial['sha256'], **{'continue': bool(a.continue_id)})
  584          fetched = {}
  585          status = None
  586          startup_deadline = time.monotonic() + 60
  587          try:
  588              if reconnect_id:
  589                  previous = connection.rpc('reconcile', identity)
  590                  acknowledge_snapshot(previous, connection, identity, log, initial['sha256'], evidence / 'desktop.json', evidence)
  591                  if a.continue_id and previous.get('state') in ('running', 'starting'):
  592                      raise ValueError('cannot continue while the original run is alive or starting; published accesses reconciled')
  593              if not a.attach:
  594                  try:
  595                      connection.rpc('launch', request, reconnect=False)
  596                  except ConnectionError:
  597                      # The launch may already have happened. Only poll this ID; never resubmit a start.
  598                      time.sleep(transport['reconnect_seconds'])
  599              while True:
  600                  status = connection.rpc('poll', identity)
  601                  if status.get('state') == 'exited':
  602                      status = connection.rpc('reconcile', identity)
  603                  if any(status.get(k) != v for k, v in identity.items()):
  604                      raise ValueError('remote run identity differs')
  605                  launch = status.get('launch')
  606                  if not a.attach and (launch is None or launch.get('request') != request['request']):
  607                      # A continue launch can still expose the prior generation's terminal record.
  608                      # Wait for this request's process before accepting any launch or completion.
  609                      if status['state'] == 'absent' or time.monotonic() >= startup_deadline:
  610                          raise ValueError('requested launch did not publish its launch record')
  611                      time.sleep(transport['poll_seconds'])
  612                      continue
  613                  if launch is not None:
  614                      if any(launch.get(k) != v for k, v in identity.items()):
  615                          raise ValueError('launch identity differs')
  616                      if a.preflight and launch.get('journal_sha256') != initial['sha256']:
  617                          raise ValueError('authoritative journal differs from original launch')
  618                      local_record(evidence / 'remote_launch.json', launch)
  619                  heartbeat = status.get('heartbeat')
  620                  if heartbeat is not None and any(heartbeat.get(k) != v for k, v in identity.items()):
  621                      raise ValueError('heartbeat identity differs')
  622                  acknowledge_snapshot(status, connection, identity, log, initial['sha256'], evidence / 'desktop.json', evidence)
  623                  if status.get('terminal') is not None:
  624                      rc = status['terminal']['rc']
  625                      break
  626                  if status['state'] in ('absent', 'exited') or status['state'] == 'starting' and time.monotonic() >= startup_deadline:
  627                      rc = 1
  628                      break
  629                  time.sleep(transport['poll_seconds'])
  630              write_json(evidence / 'remote_final_status.json', status)
  631              fetched = fetch_reports(ssh, py, remote_dir, evidence, a.preflight,
  632                                      runner=lambda argv, unused, label: connection.connected(argv, label))
  633              expected_report = 'PREFLIGHT_REPORT_CL286.md' if a.preflight else 'REPORT_CL286.md'
  634              if status.get('terminal') is None:
  635                  complete = False
  636                  if expected_report in fetched:
  637                      body = (evidence / expected_report).read_text(encoding='utf-8')
  638                      complete = json.loads(body.split('\n\n', 1)[1]).get('passed') is True if a.preflight else True
  639                  rc = 0 if complete else 1
  640                  if not complete:
  641                      save_new(evidence / 'CONTROLLER_STOP_REPORT.md', '# CL286 controller stopped\n\nRemote process is absent without a completed report. Evidence retained; no new process or role opened.\n')
  642              if not a.preflight and rc == 0 and 'REPORT_CL286.md' in fetched:
  643                  appended = append_success(task / 'REPORT_CL286.md', (evidence / 'REPORT_CL286.md').read_bytes())
  644                  write_json(evidence / 'publication.json', dict(appended=appended, sha256=fetched['REPORT_CL286.md']))
  645              return rc
  646          except BaseException as exc:
  647              if not (evidence / 'CONTROLLER_STOP_REPORT.md').exists():
  648                  save_new(evidence / 'CONTROLLER_STOP_REPORT.md', '# CL286 controller stopped\n\n' + str(exc) + '\nRemote process was not signalled.\n')
  649              raise
  650  
  651  
  652  
  653  if __name__ == '__main__':
  654      sys.exit(main())
  655  
```

## cl286_roles.py（352 行，SHA-256 84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed）

```python
    1  """Production A/B/C roles and both pre-write checks. Only scalar products leave a role."""
    2  import contextlib
    3  import csv
    4  import math
    5  import os
    6  import sys
    7  from pathlib import Path
    8  
    9  import cl286_analysis as AN
   10  from cl286_runtime import checked, checked_spec, csv_rows, digest, load, load_module, resolved, save_new
   11  
   12  
   13  class Roles:
   14      def __init__(self, cfg, binding):
   15          self.cfg, self.binding = cfg, binding
   16          self.paths = cfg['paths']
   17          self.data = Path(self.paths['data'])
   18          self.cache = self.paths['cache']
   19          sys.path.insert(0, self.paths['cl131_root'])
   20          from cl131 import cache_build, ledger, scoring, semantics
   21          from cl131 import common
   22          self.CB, self.L, self.SC, self.common = cache_build, ledger, scoring, common
   23          for module in (cache_build, ledger, scoring, semantics, common):
   24              resolved(module, Path(self.paths['cl131_root']) / 'cl131' / (module.__name__.split('.')[-1] + '.py'))
   25          self.F = load_module('cl286_forward', self.paths['forward'])
   26          for name, module in list(sys.modules.items()):
   27              if name == 'cl131' or name.startswith('cl131.'):
   28                  filename = '__init__.py' if name == 'cl131' else name.split('.')[-1] + '.py'
   29                  resolved(module, Path(self.paths['cl131_root']) / 'cl131' / filename)
   30          self.D = load_module('cl286_bound_description', self.paths['desc'])
   31          self.X = load_module('cl286_bound_cross', self.paths['cross'])
   32          self.W = load_module('cl286_bound_wrapper', self.paths['wrap'])
   33          self.C = load_module('cl286_bound_desc_wrapper', self.paths['desc_wrap'])
   34          self.SI = self.D.load_stat_inference(self.paths['stat'])
   35          self.ES = self.SC.load_ego_scorer(self.paths['scorer'])
   36          resolved(self.ES, Path(self.paths['scorer']) / 'ego_scorer.py')
   37          resolved(sys.modules['reference_predictors'], Path(self.paths['scorer']) / 'reference_predictors.py')
   38          self.city = self.D.load_city_map(self.paths['city'], cfg['city_sha256'])
   39          self.factory = self.SC.H5Truth
   40  
   41      def seed(self, seed):
   42          return self.binding['seeds'][seed]
   43  
   44      def share(self, seed, epsilon):
   45          root = getattr(self, 'output_data', self.data)
   46          return root / 'N2' / seed / str(AN.EPS.index(epsilon))
   47  
   48      def ledger_path(self, seed, epsilon):
   49          return self.data / 'N2' / seed / str(AN.EPS.index(epsilon)) / 'ledger'
   50  
   51      def open_args(self, seed):
   52          return (self.cfg['split'], self.paths['h5'], self.cache, 'scoring', load(self.seed(seed)['unlock']))
   53  
   54      def roster(self, seed):
   55          windows = AN.keyed(csv_rows(self.seed(seed)['windows']), seed)
   56          if len(windows) != self.cfg['windows'] or sum(int(r['L_w']) > 0 for r in windows.values()) != self.cfg['replaceable']:
   57              raise ValueError(f'{seed}: invalid registered window counts')
   58          if any(r['scorable'] != 'True' for r in windows.values()):
   59              raise ValueError(f'{seed}: unscorable registered window')
   60          return windows
   61  
   62      def prepare(self):
   63          for path, sha in self.cfg['gates'].items():
   64              if load(checked(path, sha)).get('passed') is not True:
   65                  raise ValueError(f'historical gate failed: {path}')
   66          checked(Path(self.cache) / 'HEADER.json', self.cfg['cache_header_sha256'])
   67          for item in self.binding['files'].values():
   68              checked(item['path'], item['sha256'])
   69          attested = {str(Path(i['path']).resolve()) for i in self.binding['files'].values()}
   70  
   71          def require(path):
   72              if str(Path(path).resolve()) not in attested:
   73                  raise ValueError(f'missing authenticated input: {path}')
   74  
   75          for seed in AN.SEEDS:
   76              src = self.seed(seed)
   77              checked(Path(src['ledger']) / 'HEADER.json', self.cfg['ledger_headers'][seed])
   78              for field, expected in self.cfg['input_sha256'][seed].items():
   79                  checked(src[field], expected)
   80              for field in ('actions', 'windows', 't1', 'unlock', 'u32', 'support_windows'):
   81                  require(src[field])
   82              for field in ('actions', 'windows'):
   83                  spec = src[field + '_spec']
   84                  for path in spec.split('::')[1:-1:2] if spec.startswith('json::') else [spec.split('::')[1]]:
   85                      require(path)
   86                  checked_spec(self.W, spec, src[field])
   87              self.common.check_split(self.cfg['split'], 'scoring', load(src['unlock']))
   88              for idx in ('HEADER.json', 'LEDGER.jsonl'):
   89                  require(Path(src['ledger']) / idx)
   90          for idx in ('HEADER.json', 'WINDOWS.jsonl'):
   91              require(Path(self.cache) / idx)
   92          for key in ('p12', 'p13', 'p23'):
   93              require(self.binding[key])
   94              checked(self.binding[key], self.cfg['input_sha256'][key])
   95          require(self.binding['seal'])
   96          checked(self.binding['seal'], self.cfg['input_sha256']['seal'])
   97          self.verify_seal()
   98          reference = self.roster(AN.SEEDS[0])
   99          for seed in AN.SEEDS[1:]:
  100              AN.check_roster(reference, self.roster(seed), seed)
  101          for key in ('p12', 'p13', 'p23'):
  102              AN.check_roster(reference, AN.keyed(csv_rows(self.binding[key]), key), key)
  103          for s in AN.SEEDS:
  104              for epsilon in AN.EPS:
  105                  share = self.share(s, epsilon)
  106                  for part in ('scoring', 'desc', 'staging', 'out', 'scoring.sha256', 'authorized-out'):
  107                      if (share / part).exists():
  108                          raise ValueError(f'output collision {share / part}')
  109  
  110      def permit_structure(self):
  111          permits = self.binding.get('cross_permitted')
  112          if not isinstance(permits, dict) or permits.get('authority') not in self.binding['files']:
  113              raise ValueError('CL168 pre-write permission unresolved: missing authority')
  114          for key in ('rho_D', 'st', 'ts'):
  115              bounds = permits.get(key)
  116              if not isinstance(bounds, list) or len(bounds) != 2 or any(type(n) is not int for n in bounds):
  117                  raise ValueError(f'CL168 {key}: expected two integer bounds')
  118              if bounds[0] > bounds[1]:
  119                  raise ValueError(f'CL168 {key}: lower bound exceeds upper bound')
  120          return permits
  121  
  122      def u32_support(self, seed, windows=None):
  123          src = self.seed(seed)
  124          support = AN.keyed(csv_rows(src['support_windows']), seed + ' support_windows')
  125          windows = self.roster(seed) if windows is None else windows
  126          want = {wid for wid, r in support.items() if int(r['L_w']) >= 32}
  127          match = [r for r in csv_rows(src['u32']) if (r['item'], r['stratum'], r['stat'], r['metric']) ==
  128                   ('common support (L_w >= 32): H^(n)', 'n=32', 'day-equal mean', 'Top-1 ADE')]
  129          if len(match) != 1 or int(match[0]['n_windows']) != len(want):
  130              raise ValueError(f'{seed}: U32 row or support mismatch')
  131          if want != {wid for wid, r in windows.items() if int(r['L_w']) >= 32}:
  132              raise ValueError(f'{seed}: U32 window identities differ')
  133          if want and AN.number(match[0]['value']) is None:
  134              raise ValueError(f'{seed}: missing U32 value')
  135          return want, match[0]
  136  
  137      def late_checks(self):
  138          self.permit_structure()
  139          reference = self.roster(AN.SEEDS[0])
  140          for seed in AN.SEEDS:
  141              self.u32_support(seed)
  142              src = self.seed(seed)
  143              self.W.read_t1b1(src['t1'])
  144              for field in ('actions', 'windows'):
  145                  checked_spec(self.W, src[field + '_spec'], src[field])
  146          needed = {'window_id', 'recording_id', 'vehicle_day', 'L_w', 'a_s', 'a_t',
  147                    'H_s', 'H_t', 'g_st', 'g_ts'}
  148          for key in ('p12', 'p13', 'p23'):
  149              rows = AN.keyed(csv_rows(self.binding[key]), key)
  150              AN.check_roster(reference, rows, key)
  151              for wid, row in rows.items():
  152                  if not needed <= row.keys():
  153                      raise ValueError(f'{key}: missing columns {sorted(needed - row.keys())}')
  154                  for side in ('s', 't'):
  155                      AN.winner(row, side)
  156                  for field in ('g_st', 'g_ts'):
  157                      AN.number(row[field])
  158          return {'seeds': list(AN.SEEDS), 'pairs': ['p12', 'p13', 'p23'], 'passed': True}
  159  
  160      def input_identities(self, seed, epsilon):
  161          src = self.seed(seed)
  162          paths = [Path(src['ledger']) / n for n in ('HEADER.json', 'LEDGER.jsonl')]
  163          if epsilon is None:
  164              paths += [self.data / m / seed / str(ai) / 'INDEX.jsonl'
  165                        for m in AN.METHODS for ai in range(len(self.F.AMPS[m]))]
  166          else:
  167              paths += [self.ledger_path(seed, epsilon) / n for n in ('HEADER.json', 'LEDGER.jsonl')]
  168          return {str(p): digest(p) for p in paths}
  169  
  170      def verify_seal(self):
  171          count = size = 0
  172          seen = set()
  173          with open(self.binding['seal'], encoding='utf-8') as stream:
  174              for line in stream:
  175                  if line.startswith('#'):
  176                      continue
  177                  sha, length, s, method, ai, amp, name = line.split()
  178                  path = self.data / name
  179                  parts = Path(name).parts
  180                  if not path.resolve().is_relative_to(self.data.resolve()) or parts[:3] != (method, s, ai):
  181                      raise ValueError(f'seal path/role mismatch {name}')
  182                  if name in seen or s not in AN.SEEDS or float(amp) != self.F.AMPS[method][int(ai)]:
  183                      raise ValueError(f'duplicate or wrong seal role {name}')
  184                  checked(path, sha)
  185                  if path.stat().st_size != int(length):
  186                      raise ValueError(f'seal byte count {path}')
  187                  seen.add(name)
  188                  count += 1
  189                  size += int(length)
  190          if (count, size) != tuple(self.cfg['seal_totals']):
  191              raise ValueError('seal inventory differs')
  192  
  193      def search(self, seed, access, windows):
  194          formal = self.seed(seed)['ledger']
  195          formal_rows = self.L._ledger_rows(formal)
  196          if formal_rows.keys() != windows.keys():
  197              raise ValueError(f'{seed}: formal/search support')
  198          indexes, results = {}, {}
  199          positive = {wid for wid, w in windows.items() if int(w['L_w']) > 0}
  200          order = sorted(windows, key=AN.utf8)
  201          self.raw_gains = {'windows': [wid for wid in order if wid in positive], 'shares': {}}
  202          for method in AN.METHODS:
  203              for ai, amp in enumerate(self.F.AMPS[method]):
  204                  directory = self.data / method / seed / str(ai)
  205                  rows = AN.keyed(self.common.read_jsonl(directory / 'INDEX.jsonl'), str(directory))
  206                  if rows.keys() != positive:
  207                      raise ValueError(f'{directory}: wrong search index support')
  208                  indexes[method, ai] = directory, rows
  209                  results[method, ai] = []
  210                  self.raw_gains['shares'][method, ai] = {'chunks': [], 'offsets': [0], 'amplitude': amp}
  211          access.acquire(*self.open_args(seed))
  212          for wi, wid in enumerate(order):
  213              w = windows[wid]
  214              Lw, k = int(w['L_w']), int(w['n_occ'])
  215              if Lw:
  216                  arr, side = self.L.load_shard(formal, formal_rows[wid])
  217                  if side['window_id'] != wid:
  218                      raise ValueError(f'{wid}: wrong formal shard')
  219                  gt, mask = access.get(wid)
  220              for (method, ai), (directory, idx) in indexes.items():
  221                  gains = []
  222                  if Lw:
  223                      noise, side = self.F.read_noise_shard(directory, idx[wid])
  224                      if (side['window_id'], str(side['seed']), side['method'], side['a'], side['w'], side['k'], side['L_w']) != (wid, seed, method, ai, wi, k, Lw):
  225                          raise ValueError(f'{wid}: wrong noise shard {directory}')
  226                      score = AN.score_draws(self.ES, arr, noise, gt, mask)
  227                      if score is None or abs(score[0] - float(w['J_S0_mm'])) > 1e-6:
  228                          raise ValueError(f'{wid}: formal baseline mismatch')
  229                      gains = score[1]
  230                      raw = self.raw_gains['shares'][method, ai]
  231                      raw['chunks'].append(gains)
  232                      raw['offsets'].append(raw['offsets'][-1] + len(gains))
  233                  reduced = AN.reduce_draws(gains, method, k, Lw)
  234                  results[method, ai].append(dict(reduced, window_id=wid, vehicle_day=w['vehicle_day'],
  235                                                  recording_id=w['recording_id'], L_w=Lw, H=float(w['H_w_mm'])))
  236          return results
  237  
  238      def score(self, seed, epsilon, access):
  239          base = self.share(seed, epsilon)
  240          self.SC.score_ledger(str(self.ledger_path(seed, epsilon)), self.cache, access.acquire(*self.open_args(seed)),
  241                               self.paths['scorer'], str(base / 'scoring'))
  242          files = [base / 'scoring' / n for n in ('actions.csv', 'windows.csv', 'SUMMARY.json')]
  243          save_new(base / 'scoring.sha256', ''.join(f'{digest(p)}  {p}\n' for p in files))
  244  
  245      def verify_scores(self, base):
  246          for name in ('actions.csv', 'windows.csv', 'SUMMARY.json'):
  247              path = base / 'scoring' / name
  248              checked_spec(self.W, f'list::{base / "scoring.sha256"}::{path}', path)
  249  
  250      def description_guard(self, base, ledger=None):
  251          self.verify_scores(base)
  252          actions = self.D.iter_action_groups(str(base / 'scoring/actions.csv'))
  253          bound = switched = 0
  254          for wid, arrays, side, meta, feats, _ in self.D.iter_ledger_windows(str(ledger or base / 'ledger'), self.cache):
  255              awid, group = next(actions, (None, None))
  256              if awid != wid or len(group) != len(arrays['a_type']):
  257                  raise ValueError(f'{wid}: invalid action group')
  258              structure = self.D.structure(side, meta, feats)
  259              swaps = []
  260              boundary_matches = 0
  261              for j, row in enumerate(group):
  262                  typ, slot, ci = (int(arrays[k][j]) for k in ('a_type', 'o_slot', 'i_index'))
  263                  candidate = side['cand_ids'][ci] if ci >= 0 else ''
  264                  if (int(row['a_type']), int(row['o_slot']), row['i_id']) != (typ, slot, candidate):
  265                      raise ValueError(f'{wid}: invalid CL152 action identity')
  266                  if typ == 2:
  267                      gain = float(row['D_mm'])
  268                      if not math.isfinite(gain):
  269                          raise ValueError(f'{wid}: invalid gain')
  270                      if ci == structure['b_i'] and slot == structure['b_o']:
  271                          boundary_matches += 1
  272                      swaps.append((-gain, slot, ci, row))
  273              if boundary_matches != int(structure['b_i'] is not None):
  274                  raise ValueError(f'{wid}: ambiguous CL152 boundary action')
  275              bound += boundary_matches
  276              if swaps:
  277                  neg, _, _, best = min(swaps, key=lambda x: x[:3])
  278                  if neg < 0 and best['mode_switch'] == 'True':
  279                      switched += 1
  280          if next(actions, None) is not None or min(bound, switched) <= 4:
  281              raise ValueError(f'CL152 pre-write stop: boundary={bound}, switching={switched}')
  282          return {'boundary': bound, 'switching': switched}
  283  
  284      def describe(self, seed, epsilon, access):
  285          base = self.share(seed, epsilon)
  286          ledger = self.ledger_path(seed, epsilon)
  287          self.description_guard(base, ledger)
  288          args = ['--cl152', self.paths['desc'], '--windows', str(base / 'scoring/windows.csv'),
  289                  '--actions', str(base / 'scoring/actions.csv'), '--summary', str(base / 'scoring/SUMMARY.json'),
  290                  '--ledger', str(ledger), '--cache', self.cache, '--city-csv', self.paths['city'],
  291                  '--list783', self.paths['list783'], '--stat-inference', self.paths['stat']]
  292          if self.C.main(['preflight'] + args):
  293              raise ValueError('CL152 preflight failed')
  294          factory = self.SC.H5Truth
  295          self.SC.H5Truth = access.acquire
  296          try:
  297              rc = self.C.main(['run'] + args + ['--h5', self.paths['h5'], '--scorer-dir', self.paths['scorer'],
  298                                '--dev-unlock-json', self.seed(seed)['unlock'], '--out', str(base / 'desc')])
  299          finally:
  300              self.SC.H5Truth = factory
  301          if rc:
  302              raise ValueError(f'CL152 return {rc}')
  303  
  304      def cross_guard(self, src, base):
  305          X = self.X
  306          ws = X.read_windows(src['windows'])
  307          wt = X.read_windows(str(base / 'scoring/windows.csv'))
  308          rows, _ = X.process(src['actions'], str(base / 'scoring/actions.csv'), ws, wt)
  309          counts = {'rho_D': sum(r['L_w'] >= 1 and r['rho_D'] is not None for r in rows),
  310                    'st': sum(r['a_s'] is not None for r in rows), 'ts': sum(r['a_t'] is not None for r in rows)}
  311          # The original specification leaves CL168 writability with the authorized decision.
  312          # Bind the permitted support ranges and their provenance in the truth-stage inputs.
  313          permits = self.permit_structure()
  314          for field, n in counts.items():
  315              bounds = permits.get(field)
  316              if not bounds or not bounds[0] <= n <= bounds[1]:
  317                  raise ValueError(f'CL168 pre-write stop: {field} count {n}')
  318          return counts
  319  
  320      def cross(self, seed, epsilon):
  321          base, src = self.share(seed, epsilon), self.seed(seed)
  322          self.verify_scores(base)
  323          self.cross_guard(src, base)
  324          idx = AN.EPS.index(epsilon)
  325          # The wrapper promotes within a private directory first; publish its complete verified set atomically.
  326          draft = base / 'authorized-out'
  327          args = {'cl168': self.paths['cross'], 'seed-a': seed, 'seed-b': f'{seed}-eps{idx}', 'm-mm': '3.2495481599264366',
  328                  'cl152': self.paths['cross_desc'], 'stat-inference': self.paths['cross_stat'], 'city-csv': self.paths['cross_city'],
  329                  'scorer-dir': self.paths['cross_scorer'], 'staging': str(base / 'staging'), 'out': str(draft),
  330                  't1b1-a': src['t1'], 't1b1-b': str(base / 'desc/T1_B1.csv')}
  331          for what in ('actions', 'windows'):
  332              path = base / 'scoring' / (what + '.csv')
  333              args.update({what + '-a': src[what], what + '-b': str(path), 'expect-' + what + '-a': src[what + '_spec'],
  334                           'expect-' + what + '-b': f'list::{base / "scoring.sha256"}::{path}'})
  335          argv = [word for name, val in args.items() for word in ('--' + name, val)]
  336          # CL168 uses its own bound scorer directory in this process.
  337          rp = Path(self.paths['cross_scorer']) / 'reference_predictors.py'
  338          old_reference = sys.modules['reference_predictors']
  339          load_module('reference_predictors', rp)
  340          try:
  341              rc = self.W.main(argv)
  342          finally:
  343              sys.modules['reference_predictors'] = old_reference
  344          if rc:
  345              hp = self.W.read_t1b1(args['t1b1-b'])[0]['H']
  346              reason = 'observed H′=0; R and dependent S/S′ NA; monotonicity unavailable' if hp == 0 else 'reconciliation/identity failed'
  347              raise ValueError(f'CL168 return {rc}: {reason}. Staging unofficial.')
  348          values = load(draft / 'WRAPPER_VALUES.json')
  349          if not values['m_consistency']['equal'] or values['original_rc'] != 0 or not load(draft / 'RUN_CHECKS.json')['reconcile']['ok']:
  350              raise ValueError('unreconciled CL168 staging')
  351          os.rename(draft, base / 'out')
  352  
```

## vendor/wrap_cl168.py（196 行，SHA-256 2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301）

```python
    1  """CL189: wrapper for CL168's cl168_cross.py (ed64ad2a...).  The original file is not changed or copied.
    2  
    3  The wrapper imports the original module, replaces only the seed-specific values listed in WRAPPER_BINDING.md, then
    4  calls the original entry point `main(argv, registered, recon)`:
    5    REGISTERED['actions_s'/'windows_s'/'actions_t'/'windows_t']  <- expected SHAs read from SHA-list / record files
    6    SEED_S, SEED_T                                                 <- --seed-a, --seed-b
    7    RECON                                                          <- H-bar and H-bar^del read from each seed's T1_B1.csv
    8    M_MM and classify.__defaults__                                 <- --m-mm (both, asserted equal to RUN_CHECKS m_mm)
    9  No computation is touched.  The original writes into a staging directory; only when it returns 0 are its files copied
   10  byte for byte into --out, together with WRAPPER_VALUES.json.  On any non-zero return nothing is written into --out
   11  and the staging directory is kept.
   12  
   13  Expected-SHA specs (CL189 supplement 01, item 1; configurable for seed 1):
   14    list::<sha-list file>::<entry>                         a line "<sha>  <entry>" of a SHA-list file
   15    json::<json file>::<dotted key>::<sha-list>::<entry>   a field of a JSON record, after checking the JSON file itself
   16                                                           against "<sha>  <entry>" of the SHA-list file
   17  """
   18  import argparse
   19  import csv
   20  import hashlib
   21  import importlib.util
   22  import json
   23  import os
   24  import shutil
   25  import sys
   26  
   27  CL168_SHA = 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902'
   28  T1B1_ROWS = {'H': 'H (oracle headroom)', 'Hdel': 'H^del (policy-legal deletion oracle)'}
   29  
   30  
   31  class WrapStop(Exception):
   32      pass
   33  
   34  
   35  def sha256_file(path):
   36      h = hashlib.sha256()
   37      with open(path, 'rb') as f:
   38          for b in iter(lambda: f.read(1 << 20), b''):
   39              h.update(b)
   40      return h.hexdigest()
   41  
   42  
   43  def read_sha_list(path, entry):
   44      hits = []
   45      with open(path, encoding='utf-8') as f:
   46          for line in f:
   47              line = line.rstrip('\r\n')
   48              if len(line) < 66 or line[64] != ' ':
   49                  continue
   50              sha, name = line[:64], line[65:].lstrip(' ')
   51              if name.startswith('*'):
   52                  name = name[1:]
   53              if name == entry:
   54                  hits.append(sha)
   55      if len(set(hits)) != 1:
   56          raise WrapStop('SHA list %s: entry %r found %d times' % (path, entry, len(hits)))
   57      return hits[0]
   58  
   59  
   60  def resolve_expected(spec):
   61      """Returns (expected sha, provenance dict)."""
   62      parts = spec.split('::')
   63      if parts[0] == 'list' and len(parts) == 3:
   64          sha = read_sha_list(parts[1], parts[2])
   65          return sha, {'kind': 'list', 'list_file': parts[1], 'list_file_sha256': sha256_file(parts[1]), 'entry': parts[2]}
   66      if parts[0] == 'json' and len(parts) == 5:
   67          jpath, key, lpath, entry = parts[1:]
   68          want = read_sha_list(lpath, entry)
   69          got = sha256_file(jpath)
   70          if got != want:
   71              raise WrapStop('record %s SHA %s != %s (from %s)' % (jpath, got, want, lpath))
   72          v = json.load(open(jpath, encoding='utf-8'))
   73          for k in key.split('.'):
   74              v = v[k]
   75          if not (isinstance(v, str) and len(v) == 64):
   76              raise WrapStop('record %s key %s is not a SHA-256' % (jpath, key))
   77          return v, {'kind': 'json', 'record_file': jpath, 'record_file_sha256': got, 'key': key, 'list_file': lpath,
   78                     'list_file_sha256': sha256_file(lpath), 'entry': entry}
   79      raise WrapStop('bad expected-SHA spec %r' % spec)
   80  
   81  
   82  def read_t1b1(path):
   83      """H-bar and H-bar^del (Top-1 ADE, all windows) from a CL152-format T1_B1.csv, full precision, by column name."""
   84      out = {}
   85      with open(path, newline='', encoding='utf-8') as f:
   86          rows = list(csv.DictReader(f))
   87      for q, item in T1B1_ROWS.items():
   88          hit = [r for r in rows if r['item'] == item and r['metric'] == 'Top-1 ADE' and r['stratum'] == 'all'
   89                 and r['stat'] == 'day-equal mean']
   90          if len(hit) != 1:
   91              raise WrapStop('%s: %d rows for %r' % (path, len(hit), item))
   92          out[q] = float(hit[0]['value'])
   93      return out, {'file': path, 'file_sha256': sha256_file(path), 'column': 'value',
   94                   'rows': {q: {'item': it, 'metric': 'Top-1 ADE', 'stratum': 'all', 'stat': 'day-equal mean'}
   95                            for q, it in T1B1_ROWS.items()}}
   96  
   97  
   98  def load_original(path):
   99      got = sha256_file(path)
  100      if got != CL168_SHA:
  101          raise WrapStop('cl168_cross.py SHA %s != %s' % (got, CL168_SHA))
  102      spec = importlib.util.spec_from_file_location('cl168_cross', path)
  103      mod = importlib.util.module_from_spec(spec)
  104      sys.modules[spec.name] = mod
  105      spec.loader.exec_module(mod)
  106      return mod
  107  
  108  
  109  def parser():
  110      ap = argparse.ArgumentParser(description='CL189 wrapper for cl168_cross.py')
  111      for k in ('cl168', 'seed-a', 'seed-b', 'actions-a', 'windows-a', 'actions-b', 'windows-b',
  112                'expect-actions-a', 'expect-windows-a', 'expect-actions-b', 'expect-windows-b', 't1b1-a', 't1b1-b',
  113                'm-mm', 'cl152', 'stat-inference', 'city-csv', 'scorer-dir', 'staging', 'out'):
  114          ap.add_argument('--' + k, required=True)
  115      return ap
  116  
  117  
  118  def run(a, _test_common=None):
  119      if a.seed_a == a.seed_b:
  120          raise WrapStop('the two seed identifiers are equal')
  121      for d in (a.staging, a.out):
  122          if os.path.exists(d) and os.listdir(d):
  123              raise WrapStop('%s exists and is not empty' % d)
  124      X = load_original(a.cl168)
  125      m = float(a.m_mm)
  126      exp, prov = {}, {}
  127      for role, spec in (('actions_s', a.expect_actions_a), ('windows_s', a.expect_windows_a),
  128                         ('actions_t', a.expect_actions_b), ('windows_t', a.expect_windows_b)):
  129          exp[role], prov[role] = resolve_expected(spec)
  130      ra, pa = read_t1b1(a.t1b1_a)
  131      rb, pb = read_t1b1(a.t1b1_b)
  132      registered = dict(X.REGISTERED)
  133      registered.update(exp)
  134      if _test_common:                                   # synthetic tests only (not reachable from the CLI)
  135          registered.update(_test_common)
  136      recon = {a.seed_a: ra, a.seed_b: rb}
  137      original = {'SEED_S': X.SEED_S, 'SEED_T': X.SEED_T, 'M_MM': X.M_MM, 'classify_default_m': X.classify.__defaults__[0],
  138                  'RECON': X.RECON, 'REGISTERED_seed_keys': {k: X.REGISTERED[k] for k in exp}}
  139      # ---- value replacement only
  140      X.SEED_S, X.SEED_T = a.seed_a, a.seed_b
  141      X.REGISTERED, X.RECON = registered, recon
  142      X.M_MM = m
  143      X.classify.__defaults__ = (m,)
  144      argv = ['--actions-s', a.actions_a, '--windows-s', a.windows_a, '--actions-t', a.actions_b, '--windows-t', a.windows_b,
  145              '--cl152', a.cl152, '--stat-inference', a.stat_inference, '--city-csv', a.city_csv, '--scorer-dir', a.scorer_dir,
  146              '--out', a.staging]
  147      rc = X.main(argv, registered, recon)
  148      if rc != 0:
  149          print('[wrap_cl168] original returned rc=%s; nothing written to %s; staging kept at %s' % (rc, a.out, a.staging),
  150                file=sys.stderr)
  151          return rc
  152      rcj = json.load(open(os.path.join(a.staging, 'RUN_CHECKS.json'), encoding='utf-8'))
  153      m_checks = rcj['checks']['m_mm']
  154      if not (X.M_MM == X.classify.__defaults__[0] == m_checks == m):
  155          print('[wrap_cl168] M_MM / classify default / RUN_CHECKS m_mm disagree; nothing written to %s' % a.out,
  156                file=sys.stderr)
  157          return 5
  158      os.makedirs(a.out, exist_ok=True)
  159      files = sorted(os.listdir(a.staging))
  160      for fn in files:
  161          shutil.copyfile(os.path.join(a.staging, fn), os.path.join(a.out, fn))
  162      values = {
  163          'wrapper': 'wrap_cl168.py', 'original': {'path': a.cl168, 'sha256': CL168_SHA},
  164          'seeds': {'seed_a (original SEED_S, suffix _s)': a.seed_a, 'seed_b (original SEED_T, suffix _t)': a.seed_b},
  165          'replaced': {
  166              'SEED_S': a.seed_a, 'SEED_T': a.seed_b,
  167              'REGISTERED': {k: {'value': exp[k], 'source': prov[k]} for k in exp},
  168              'RECON': {a.seed_a: {'value': ra, 'source': pa}, a.seed_b: {'value': rb, 'source': pb}},
  169              'M_MM': {'value': m, 'source': '--m-mm command-line argument %r' % a.m_mm},
  170              'classify.__defaults__': [m],
  171          },
  172          'm_consistency': {'module_M_MM': X.M_MM, 'classify_default_m': X.classify.__defaults__[0],
  173                            'RUN_CHECKS_m_mm': m_checks, 'equal': True},
  174          'original_values_before_replacement': original,
  175          'inputs': {'actions_a': a.actions_a, 'windows_a': a.windows_a, 'actions_b': a.actions_b, 'windows_b': a.windows_b},
  176          'staging': a.staging, 'copied_files': files, 'original_rc': rc,
  177          'test_only_common_override': _test_common or None,
  178      }
  179      with open(os.path.join(a.out, 'WRAPPER_VALUES.json'), 'w', encoding='utf-8', newline='\n') as f:
  180          json.dump(values, f, indent=1, sort_keys=True, ensure_ascii=False)
  181      print('[wrap_cl168] rc=0; %d files copied to %s' % (len(files), a.out), file=sys.stderr)
  182      return 0
  183  
  184  
  185  def main(argv=None, _test_common=None):
  186      a = parser().parse_args(argv)
  187      try:
  188          return run(a, _test_common)
  189      except WrapStop as e:
  190          print('[wrap_cl168] STOP: %s' % e, file=sys.stderr)
  191          return 7
  192  
  193  
  194  if __name__ == '__main__':
  195      sys.exit(main())
  196  
```

## config.json 相关行（SHA-256 09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03）

```json
    1  {
    2    "paths": {
    3      "run": "/home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01",
    4      "data": "/home/thsxw/cl131/cl286_noise_controls_data",
    5      "cache": "/home/thsxw/cl131/formal_s20261007/cache_v2",
    6      "cl131_root": "/home/thsxw/cl131/formal_s20261007/code",
    7      "forward": "/home/thsxw/cl131/cl286_noise_controls_execution/code_b/cl286_forward.py",
    8      "desc": "/home/thsxw/cl131/formal_s20261006/cl182/cl152_desc.py",
    9      "desc_wrap": "/home/thsxw/cl131/formal_s20261006/cl182/cl167_wrap.py",
   10      "wrap": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/vendor/wrap_cl168.py",
   11      "cross": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment01/vendor/cl168_cross.py",
   12      "cross_desc": "/home/thsxw/cl131/cl168_cross_seed/cl152_desc.py",
   13      "cross_city": "/home/thsxw/cl131/cl168_cross_seed/inputs/development_v2_full_recordings.csv",
   14      "cross_stat": "/home/thsxw/cl131/cl168_cross_seed/stat_inference.py",
  ...
   88      "sha256": "86a2df43bf8946b283d487ce066091742bfbf1c55f10956d799199c0b685a1f0"
   89    },
   90    "split": "dev",
   91    "windows": 2915,
   92    "replaceable": 2455,
   93    "free_bytes": 1000000000000,
   94    "seal_totals": [
   95      76470,
   96      132790457160
   97    ],
   98    "gates": {
   99      "/home/thsxw/cl131/cl286_noise_controls_execution/gates/GATE_P.json": "f78b9499f3d72a3fcc27444736eecba5d66704968d7bc395eb326ea64e8a82eb",
  100      "/home/thsxw/cl131/cl286_noise_controls_execution/gates/GATE_T.json": "9bc78fc8f45ab24b907beac88688f3ad62b9348cb8d69b48ae33781962a43fa3",
  101      "/home/thsxw/cl131/cl286_noise_controls_execution/gates/GATE_U.json": "3843ca2008d2711d24c69e9976126d4eef69cef908c5fe51efa75d53354a7b80",
  102      "/home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/GATE_K.json": "aaa496a92b76132ad9750b313f49eebca6304b89daf882f60fd386943bdab0ff",
  103      "/home/thsxw/cl131/cl286_noise_controls_execution/gates/GATE_PSEUDOTRUTH.json": "1eaf868ee56851c25a8ee88c980b4613d9e8ea93451ca4bf5edad52113f4180e",
  104      "/home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/GATE_R.json": "8aa69eaefe9f472f0679de1c1650cc2f0e678f4cb18f48bf83374093fc4be246",
  105      "/home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/GATE_V.json": "86a2df43bf8946b283d487ce066091742bfbf1c55f10956d799199c0b685a1f0",
  106      "/home/thsxw/cl131/cl286_noise_controls_execution/stageB/gates/GATE_SEAL.json": "a229d86b9a53bcb043fe9537506cddb676582131fe6b419952c1fff5d63752a2"
  107    },
  108    "cache_header_sha256": "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002",
  109    "ledger_headers": {
  110      "20261006": "7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491",
  111      "20261007": "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e",
  112      "20261008": "9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42"
  113    },
  114    "desktop": {
  115      "python": "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  116      "ssh": "C:\\Windows\\System32\\OpenSSH\\ssh.exe",
  117      "target": "thsxw@10.4.42.241",
  118      "free_bytes": 80000000000
  119    },
  120    "launch": {
  121      "work": "/home/thsxw/cl131/cl286_noise_controls_execution",
  122      "python": "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
  123    },
  124    "training_watch": {
  125      "path": "/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9/timing_rank0.jsonl",
  126      "end_record": "/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9/run_end_record.json",
  127      "format": "train_entry.py on_train_batch_end monotonic timing, batch_idx 0 establishes epoch start",
  128      "interval_seconds": 5,
  129      "max_epoch_seconds": 1800
  130    },
  131    "access_authorities": [
  132      {
  133        "name": "冻结登记",
  134        "path": "/home/thsxw/cl131/cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md",
  135        "sha256": "b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79",
  ...
  263    },
  264    "transport": {
  265      "poll_seconds": 30,
  266      "reconnect_seconds": 60,
  267      "ack_wait_hours": 24,
  268      "heartbeat_seconds": 60
  269    }
  270  }
  ...
```

## 审查方为修订 12 提出的性质与演练情形（派发原文）

```text
**要的性质（科学约束：访问记录与实际一致；登记计算、15 次的次序与访问次数、两条容量线的数值一律不变）：**
- **性质 1（开访前的容量拒绝可以接续）：** 一个新角色开访之前，运行目录或 DATA 所在文件系统低于容量线而被拒，运行停在现有接续路径接受的终态；被拒角色没有任何开访证据（草稿、打开标记、actual、interrupted 都没有）；已完成角色的回执与应答原样保留。终态要如实写明是容量拒绝，不得借用别的原因。容量恢复、负责人同意接续之后：已完成的前缀照原样恢复，不重开；第一个没用过的角色恰好打开一次；15 个角色照登记次序与计数走完。同一运行里拒绝两次，也要能这样走完。接续时恢复已完成角色，不得因容量线被挡在前面。
- **性质 2（读完的访问留得住，有上限）：** 一个角色读完之后，若容量线判定不过，这个角色**必需的**续跑记录仍然写下：B 只计子进程写的三份——DATA 下的续跑载荷、工作目录里指向它的引用、该角色的 `actual.json`，三者总字节不超过上限 B。B 由你取全规模合成载荷（8 个份额乘全部窗）实测最大值的两倍，测法与数值写进验收计划；B 作为常量写在 `cl286_truth.py` 里，旁边注明出处。写下之后该角色照常记 completed，随后的记账写入照常进行、不受容量线限制、不计入 B：日志层的回执信封、远端应答文件、`acknowledged.json`、心跳、终态记录与停止报告（修订 11 里这些写入本来就不判容量线）。桌面把该角色追加进日志并持久应答之后，运行才在下一个角色开访之前按性质 1 停下。文件系统真的写不进去（如 ENOSPC、权限、fsync 失败）时，照旧记 stopped，不放宽。逐次收益 NPZ 照旧受容量线约束，写不成记 `not_written`。
- **性质 3（不回归）：** 容量充足的一切路径，与修订 11 的结果逐字节相同；修订 11 的单元测试与本机回归矩阵照原判据通过。

**必须失败的情形（写进验收计划，运行前记下计划摘要）：**
- 性质 1：同一序列放到修订 11 字节上跑，必须以不能接续的终态结束。把一个 stopped 的 actual 当作 completed 恢复，你的检查必须失败。打开标记不完整、开访次数不明的角色，必须仍然不能自动接续。
- 性质 2：载荷超过 B 时，你的检查必须让该角色记 stopped；文件系统写不进时也必须记 stopped。
- 性质 3：修订 11 的全部单元判例照原判据。

演练情形（241，合成真值，真实次序）：

- **F4a：** A1、A2 完成并应答之后，A3 开访前容量不足。判据：终态为容量拒绝且可接续；A3 没有任何开访证据；接续后 A1、A2 走恢复分支、各只派生一次，A3 恰好打开一次，15 个角色、6 次 CL168 全部完成，报告与发布记录存在。
- **F4b：** A2 读完之后容量判定不过。判据：A2 的三份续跑记录写下且不超过 B，A2 记 completed；**在 A3 开访之前**，本地日志副本里已有 A2 的编号条目，远端 A2 的应答文件与 `acknowledged.json` 都已持久；运行在 A3 之前停在可接续的终态，A3 没有任何开访证据；接续后同 F4a 走完。
- **F4c：** 一次接续之后，在 B 或 C 角色之前再拒绝一次。判据：再次停在可接续终态；第二次接续后走完，每个角色在整个运行里只派生一次。
```
