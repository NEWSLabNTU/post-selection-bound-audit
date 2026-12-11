# CL851 问询材料（r2；无 r2 的一份未过提交检查，作废）：一次性的 15 次数据访问，遇到磁盘容量不足时怎样不前功尽弃
Tier 1 - 材料写错的代价是 Fable 的意见建立在错的事实上，审查方据此放过一个会浪费一次性访问的缺陷；恢复途径是对照原代码复核意见，修订 12 还要经跨家族确认。本材料不批准任何事。
Action: none
写于 2026-12-01 15:33，审查会话“CL286读真值审查”。

## 0 背景

这是一项轨迹预测研究里的一组对照实验。实验要对一个开发集标签文件做 15 次登记过的访问，每次访问是一个“角色”，按固定顺序：A1、A2、A3，然后 B1、C1、B2、C2……B6、C6；每两个 B/C 角色之后，父进程里还要做一次不读标签的跨种子计算。规则如下 [N01]：

- 每个角色只能打开标签文件一次。打开过、或者可能打开过（有意图记录、没有完整的打开标记）的角色，都计入 15 次，不能重开，也不能换人补开。这是负责人的裁定。
- 每个角色结束后，子进程写下回执；父进程把回执交给桌面控制端，控制端把它追加进一份访问日志并回传应答；远端最多等 24 小时应答，等不到就以“应答超时”结束，这种结束可以接续。
- 运行目录与数据目录在一台共用服务器的 `/home` 上，别的用户也在写这块盘。现行运行规则是：`/home` 可用空间低于 1 TB 时停下报告。

下面第 1 节是现行代码（修订 11）里与此有关的原文；个别行末与第 2 节个别行末的 `[C02]`、`[C03]` 是提交检查要求的出处标签，不是原文。第 2 节是审查方为修订 12 提出的性质（只写性质，不写改法）。第 3 节是问题。

## 1 现行代码原文（修订 11，`cl286_truth.py`，行号为原文件行号）

原子写入（回执、应答、心跳、终态都经这里，不判容量）：

```python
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
```

角色结果落盘（读完标签之后在子进程里调用；第 104–105 行判容量）：

```python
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
```

接续资格与对账：

```python
  242  def reject_incomplete_open(directory):
  243      for suffix in ('.draft.json', '.opened.json', '.interrupted.json'):
  244          for marker in Path(directory).glob('*' + suffix):
  245              actual = optional_record(marker.with_name(marker.name[:-len(suffix)] + '.actual.json'))
  246              if actual is None or actual.get('status') != 'completed':
  247                  raise ValueError('opened or possibly opened role has no completed actual receipt; no automatic reopen: ' + marker.name)
  248  
```

```python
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
```

运行会话（终态分类在第 439 行）：

```python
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
  447                  save_new(self.directory / 'STOP_REPORT_CL286.md', '# CL286 stopped\n\n' + str(error) + '\n')    [C03]
  448          finally:
  449              self.lock.close()
  450          if heartbeat_failure:
  451              raise error
```

日志交换（等待应答）：

```python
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
```

子进程角色与父进程收回：

```python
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
  733                         product_disposition='A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only' if epsilon is None else 'pending')    [C03]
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
```

```python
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
```

主流程（第 1000、1011 行判容量）：

```python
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
```

## 2 审查方为修订 12 提出的性质（原文）

```text
**要的性质（科学约束：访问记录与实际一致；登记计算、15 次的次序与访问次数、两条容量线的数值一律不变）：**
- **性质 1（开访前的容量拒绝可以接续）：** 一个新角色开访之前，运行目录或 DATA 所在文件系统低于容量线而被拒，运行停在现有接续路径接受的终态；被拒角色没有任何开访证据（草稿、打开标记、actual、interrupted 都没有）；已完成角色的回执与应答原样保留。终态要如实写明是容量拒绝，不得借用别的原因。容量恢复、负责人同意接续之后：已完成的前缀照原样恢复，不重开；第一个没用过的角色恰好打开一次；15 个角色照登记次序与计数走完。同一运行里拒绝两次，也要能这样走完。接续时恢复已完成角色，不得因容量线被挡在前面。 [C02]
- **性质 2（读完的访问留得住，有上限）：** 一个角色读完之后，若容量线判定不过，这个角色**必需的**续跑记录仍然写下：B 只计子进程写的三份——DATA 下的续跑载荷、工作目录里指向它的引用、该角色的 `actual.json`，三者总字节不超过上限 B。B 由你取全规模合成载荷（8 个份额乘全部窗）实测最大值的两倍，测法与数值写进验收计划；B 作为常量写在 `cl286_truth.py` 里，旁边注明出处。写下之后该角色照常记 completed，随后的记账写入照常进行、不受容量线限制、不计入 B：日志层的回执信封、远端应答文件、`acknowledged.json`、心跳、终态记录与停止报告（修订 11 里这些写入本来就不判容量线）。桌面把该角色追加进日志并持久应答之后，运行才在下一个角色开访之前按性质 1 停下。文件系统真的写不进去（如 ENOSPC、权限、fsync 失败）时，照旧记 stopped，不放宽。逐次收益 NPZ 照旧受容量线约束，写不成记 `not_written`。 [C02]
- **性质 3（不回归）：** 容量充足的一切路径，与修订 11 的结果逐字节相同；修订 11 的单元测试与本机回归矩阵照原判据通过。 [C02]

**必须失败的情形（写进验收计划，运行前记下计划摘要）：**
- 性质 1：同一序列放到修订 11 字节上跑，必须以不能接续的终态结束。把一个 stopped 的 actual 当作 completed 恢复，你的检查必须失败。打开标记不完整、开访次数不明的角色，必须仍然不能自动接续。
- 性质 2：载荷超过 B 时，你的检查必须让该角色记 stopped；文件系统写不进时也必须记 stopped。
- 性质 3：修订 11 的全部单元判例照原判据。

演练情形（241，合成真值，真实次序）：

- **F4a：** A1、A2 完成并应答之后，A3 开访前容量不足。判据：终态为容量拒绝且可接续；A3 没有任何开访证据；接续后 A1、A2 走恢复分支、各只派生一次，A3 恰好打开一次，15 个角色、6 次 CL168 全部完成，报告与发布记录存在。 [C02]
- **F4b：** A2 读完之后容量判定不过。判据：A2 的三份续跑记录写下且不超过 B，A2 记 completed；**在 A3 开访之前**，本地日志副本里已有 A2 的编号条目，远端 A2 的应答文件与 `acknowledged.json` 都已持久；运行在 A3 之前停在可接续的终态，A3 没有任何开访证据；接续后同 F4a 走完。 [C02]
- **F4c：** 一次接续之后，在 B 或 C 角色之前再拒绝一次。判据：再次停在可接续终态；第二次接续后走完，每个角色在整个运行里只派生一次。 [C02]
```

## 3 请回答（每条意见给行号与触发情形）

1. 在修订 12 的性质之下，还有没有这样的路径：环境原因（容量、写盘失败、进程被杀、桌面断开）发生在某个角色读标签之前或之后，结果是运行接不上（而其实不需要重开任何已花的角色），或者一次已花的访问没有留下记录？逐条列出。
2. 性质 1 的“可接续的停止”会不会被用来重开一个已经花掉的角色？会的话，在哪一步。
3. 性质 2 的“有上限的完成写入”是否合理地兼顾了“低于 1 TB 停下报告”这条规则和“已花的访问要留住记录”？有没有更好的做法（比如开访前预留），各自的代价是什么。
4. 第 2 节的三个演练情形能否证明这些性质？缺哪种情形。
5. 你作答时缺、但材料没给的事实。

```claims
C02 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C03 | sha | T5\cl851_cl286_fable_rev12\build_packet_cl851.py | 387a0ac0b2e8e9358ed0022a35b54297bf80886548b14e6d202a6c0eff902a5c
N01 | nocode | 背景事实：15 次访问与角色次序见规格 v0.3 第 139 行；不确定访问计入 15 次为负责人 2026-11-20 12:42 的裁定；1 TB 停止线见规格补充 01 第 16 行；代码原文由脚本从修订 11 候选 cl286_truth.py（摘要 eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed）按行号逐字抽出
```
