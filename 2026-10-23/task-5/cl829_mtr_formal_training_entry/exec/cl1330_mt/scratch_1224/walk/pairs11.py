A, B, E = 'walk_body_1.md', 'walk_body_2.md', 'evi_body_2.md'
R = {A: [
 ('此后进程死掉，也能从盘上收尾，不用再开标签（第 32 步）。', '此后进程死掉，也能从盘上收尾，不用再开标签（第 32 步） {{L seed41.py | """The process of the read is gone and its records are there. Nothing is computed;}}。'),
 ('放行件、运行目录的上一层、备用目录权限不对，第 4 步拒绝；`signed`、`watch` 的权限程序不核，要自己看；打开前',
  '放行件、运行目录的上一层、备用目录权限不对，第 4 步拒绝；`signed`、`watch` 的权限程序不核，要自己看 {{L release41.py | rights of files other than the release;}}；打开前'),
 ], B: [
 ('（第 23 到 27 步）和读不出一样自动再试，一直不够就只给 `end`，这一颗没了；', '（第 23 到 27 步）和读不出一样自动再试，一直不够就只给 `end` {{L seed41.py | (\'stage\', \'end\') if self.truth.scanned is not None else (\'end\',)}}，这一颗没了；'),
 ('| 17 | 真标签源在这一颗的进程里被拒时，`HOLD` 写的那一栏；', '| 17 | 真标签源在这一颗的进程里被拒时，`HOLD` 写的那一栏 {{L seed41.py | windows=getattr(self.truth.source, \'wrong\', {}))}}；'),
 ('| 19 | 空着的内存不到 16 GB 就不起（第 17、45 步） |', '| 19 | 空着的内存不到 16 GB 就不起（第 17、45 步） {{L seed41.py | need(c.available_gb() >= MEMORY_GB or rel.mode == \'made-up\', \'memory\')}} |'),
 ('|放行件整套：字段、文件在不在、权限、程序文件夹、摘要、登记页、签字|每次起跑都核|', '|放行件整套：字段、文件在不在、权限、程序文件夹、摘要、登记页、签字|每次起跑都核 {{L parent41.py | rel = c.release(path, expected)}}|'),
 ('|前面各颗的 `HANDED`|—|没有就不起，不花；', '|前面各颗的 `HANDED` {{L seed41.py | need(read_json(r.path(\'HANDED\', s))[\'release\'] == rel.sha, \'order_of_seeds\')}}|—|没有就不起，不花；'),
 ('06 没过，看守停下来报，不起 07；`P all` 里 07 没过，看守只报，08 会接着自己起。', '06 没过，看守停下来报，不起 07；`P all` 里 07 没过，看守只报，08 会接着自己起 {{L parent41.py | for name in STEPS if what == \'all\' else (what,):}}。'),
 ('没有结论：每颗停在 `acceptance_refused`；合并退出 1，可以再给|', '没有结论：每颗停在 `acceptance_refused` {{L seed41.py | x = self.wait(\'acceptance_refused\'}}；合并退出 1，可以再给|'),
 ('而这一段里任何一处核对反复不过时，怎么办（9）。', '而这一段里任何一处核对反复不过时，怎么办（9） {{L staged_r11.py | private.failed(seed,\'F\' if \'F\' not in receipts else \'fit\',type(e).__name__)}}。'),
 ('定稿程序全规模落盘、验收一颗（14）；恰好一颗通过的合并（22）。', '定稿程序全规模落盘、验收一颗（14）；三颗里只过一颗的合并（22）。'),
 ], E: [
 ('一、', '一、')] }
del R[E]
R[E] = [('`F_decision` 是后来加的，没有在全规模下落过盘；', '`F_decision` 是后来加的，没有在全规模下落过盘 {{L staged_r11.py | keep(out,private,\'F_decision\',lambda:decision42.record(out,z,scored))}}；')]
