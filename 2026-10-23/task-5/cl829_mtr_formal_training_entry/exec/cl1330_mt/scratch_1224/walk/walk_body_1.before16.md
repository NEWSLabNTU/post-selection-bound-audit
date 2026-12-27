# MTR WOMD 首读走查表

Tier 3 - 若有错，首读可能在标签打开之后才失败，花掉的那一颗拿不回来；首读批准之前都能改正 {{N 分级与范围说明}}。
Action: none

MTR WOMD（241），Claude Code。{{NOW}}，台北时间。照统筹 12-24 13:17 的话写 {{E records/RULING_20261224_1317.txt | 从生产入口到最后一次写盘，每步一行}}，格式照 NDPNet 那两份 {{S cl1329_keyan11/ndp_t1_prelaunch/WALK_NDP_T1_FINAL01_20261224.md}}。**这份不是放行，首读没有批。** 写它时没有连服务器，没有打开标签和标注，也没有报账本里的任何读数。

走的是放行草稿写的那一套：程序 80 个文件，主机 241，三颗 20261006、20261007、20261008（下面写 06、07、08），每颗 5,858 窗 {{S RELEASE_DRAFT_MTR_WOMD_20261224.json}}。起跑次序照看守说明：`check`、`prelabel`、`20261006`、看四处、`all` {{S WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md}}。

**一颗在哪里算花掉，在哪里算保住：**

- `ACCESS_<颗>.jsonl` 写成，这一颗就花掉了，标签从这里开始读（第 22 步）。
- `F_product` 封存，这一颗的**主结果**就保住了：此后进程死掉，也能从盘上收尾，不用再开标签（第 32 步） {{L seed41.py | """The process of the read is gone and its records are there. Nothing is computed;}}。那时还没封存的几份统计和 C，进程没了就没有了。
- **两者之间这样就没了**：进程死掉；或标签没有读全；或同样的失败重来还是一样。这一颗没了，后面两颗也起不来。

**“哪次跑过”一栏用的词**

- **真账本预跑**：12-24 02:23 到 11:39，241，三颗真账本、真输入，正式程序 `prelabel41.py` {{E records/final_numbers/dress_numbers.txt | prelabel rc 0}}。标签源关着，真值是用预测造的替身，毫米容差收紧到十分之一。整段统计都算到底，含第二条独立通道和 C。**但记录不落盘，不验收，不交接，不合并**，而且有意把恒速预测挪远 100 米，让三颗都过可用性检查 {{L prelabel41.py | far.cv = [None if x is None else x + 100. for x in src.cv]}}。
- **241 的 60 窗**：12-24，241，造的数，定稿程序，31 项都走完 {{E records/site241/w19.txt | 60 windows: 31 cases with rc 0, none without}}，其中 24 项经过正式入口，其余是准备、比较和单独调标签源。**账本分片是现造在内存里的，从不在盘上** {{E first_read_final/rehearsal/run41.py | its shards are never on disk and all seeds pass}}。其中一套用 60 个造的场景文件和造的标注文件，走的就是正式标签源那个类 {{E records/site241/b07_b08_look1.txt | same rc 0 | files=38 failed=0}}。照看守说明逐条走的那一趟也算在这里 {{E records/site241/b12_watch.txt | watch rc 0 | checks=26 failed=0}}。
- **只在本机**：本机的 74 个测试，造的数，每套 60 窗以下 {{E records/final32/programs.txt | code/store41.py}}。
- **第一版全规模**：12-23，241，造的数，三颗各 5,858 窗，从免标签那一遍走到合并，记录真的落盘、验收 {{E first_read_parent/records/trial_numbers41.txt | a03 first step started}}。账本分片同样是现造的。用的是第一版交付前的一稿，和第一版交付的差在进程死后接手那一段；**定稿没有做过这一趟**。
- **没跑过**：上面四种都没有走到。上面四种合起来也有一样没盖住：在 241 上，从盘上读账本的同时把记录写下去；那只在本机 25 窗走过。后面的“二-3”指第二节第 3 条。

## 一　走查表

### 甲　标签打开之前：摆放、检查、免标签那一遍

这一段失败，什么也没花掉。只走过 `check` 的，放行件改了重签就行；`prelabel` 已经建了运行目录的，要重签、换运行目录、把免标签那一遍重跑。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 1 | 会话在 241 上摆好签过的放行件、`signed`、`watch` 两个文件夹和备用目录，权限 0700；放行件 0600 | 签过的五份文件 | 首读目录 | 放行件、运行目录的上一层、备用目录权限不对，第 4 步拒绝；`signed`、`watch` 的权限程序不核，要自己看 {{L release41.py | rights of files other than the release;}}；打开前 | 无 | 60 窗那次是测试程序自己摆的，没有 `signed`、`watch`；会话亲手摆过的是真账本预跑那份。这一套真名没跑过 |
| 2 | 会话在共用访问日志写“开始”一行。程序不写这份日志，也不核有没有写 {{L release41.py | it lies on the PC; no program opens it}} | 放行件、程序清单、批示的摘要 | 一行 JSON | 忘了写，没有程序会拦；打开前 | 派发和看守说明要的开始记录，事后不能如实补 | 没跑过（二-26） |
| 3 | 开 tmux，绑八个核，定义 `P`。子进程的核靠继承，程序自己不绑 {{L parent41.py | def environment():}} | — | 绑好的窗口 | 换了窗口没有重绑，程序照跑，用到别人的核；打开前 | 无 | 241 的 60 窗，读回八个核都对 |
| 4 | `P check`：父进程核放行件 {{L parent41.py | rel = c.release(path, expected)}}。摘要、字段、主机、用户、解释器版本 {{L release41.py | need([d['interpreter'][k] for k in ('path', 'python', 'numpy')]}}；文件在不在、程序文件夹不多不少 {{L release41.py | need(tree(base) == set(d['code']), 'code_files')}}；放行期 {{L release41.py | 'not_valid_now')}}；程序、解释器、输入清单、账本清单逐份核摘要 {{L release41.py | need(all(hashed(base / k) == pin for k, pin in d['code'].items()), 'code_digest')}} | 放行件写到的文件，不含账本分片、各窗输入和标签文件；改正表的三份只看在不在；绑定文件和解码程序这里连在不在都不看，到第 9、10 步才核 | 只印一行 `accepted` | 任何一项不符；打开前 | 无 | 真账本预跑，除登记页、签字、标签那几栏 |
| 5 | 同上，登记页与签字：登记页里要有两个程序的摘要，签字里要有登记页的摘要 {{L release41.py | 'registration_page')}}；标签那几栏必须是认定的四个位置、三个摘要 {{L release41.py | ATTACHED[d['labels']['kind']](d['labels'])}} | 登记页、签字、解锁文件、批示 | — | 登记页、签字、标签那几栏对不上就拒。**容差的大小、解锁文件和批示里写了什么、账本的 `receipt` 和 `closed` 是不是验收的那一份，程序都不核，要人逐项对**；打开前 | 无 | 241 上按正式放行件核：没跑过。本机用草稿填假值走通；当时没核的 54 份里，52 份在服务器上，真账本预跑时核过，另两份（批示、解锁文件）还不存在 {{E records/final_numbers/draft_check42.txt | filled with dummies -> ACCEPTED mode real free False}} |
| 6 | `P prelabel`：再核一遍放行件，建运行目录，先用临时名，建全了才改名 {{L parent41.py | os.rename(new, r.root)}}；同一放行件只能建一次 {{L parent41.py | 'root_was_made_before')}} | 放行件 | `root` 及 `admin`、`orders`、`joint` | 盘满；目录是别的放行件的；目录建过又搬走了；放行件在两次读取之间变了；打开前 | 无。盘满腾出地方、放行件放回原样，同一条命令再给；另两种同一条命令永远拒，要放回原处，或换目录重签 | 真账本预跑，目录名不同 |
| 7 | 只许一个父进程 {{L parent41.py | 'another_parent_is_running')}} | `LOCK` | 锁，父进程在就一直占着 | 已有父进程；打开前后都可能 | 无 | 定稿只在本机，第一版在 241 上走过 {{S records/final32/run41_gen60_parents.txt}} |
| 8 | 免标签那一遍，三颗一起起：空着的内存不到 22 GB 不起 {{L parent41.py | c.available_gb() >= 6 * len(todo) + 4, 'memory')}}；三个子进程 {{L parent41.py | codes = [finish(r, x) for x in}} | 可用内存 | `START_`、`.out`、`.err` | 内存不够；**父进程死了而三个子进程还在时，同一条命令会再起一套，程序不拦，先看进程**；打开前 | 无 | 真账本预跑 |
| 9 | 子进程先核放行件，再载入正式读取要用的程序 {{L prelabel41.py | for name in ('seed41', 'joint41', 'check_records42', 'check_extra42'):}}；名册必须是 5,858 窗、5,867 个场景 {{L prelabel41.py | src.scenes == SCENES), 'roster')}}；改正表、抽签；各窗历史逐份核摘要 {{L prelabel41.py | src.histories()}} | 名册、改正表、5,858 份输入 | 都在内存 | 任一不符、读盘错；打开前 | 这一颗的那一遍 | 真账本预跑 |
| 10 | **第一次问标签源，只看不开** {{L prelabel41.py | labels41.attach(rel, src.files, seed, labels41.rows(src)).ready()}}：核绑定文件；5,858 个场景文件和标注文件在不在、能不能读 {{L labels41.py | 'label_source_absent') ## 2}}；载入标注的解码程序 {{L labels41.py | with closed('label_proto'):}} | 绑定文件、解码程序；标签文件只看状态 | — | 缺文件、是链接、没有读权限、解码程序载入不了；打开前 | 无 | 绑定文件那一半在 241 上对真文件走过，5,858 窗都过，用的是定稿前一版，这两个函数后来没有改 {{E records/site241/b04.txt | bindings and past accepted for windows 5858 of 5858 ## 1}}。解码程序：241 的 60 窗载入过同样字节的一份。真位置上“在不在、能不能读”：没跑过，要到这里才第一次问 |
| 11 | 四本账本的清单；四本账本从头到尾读一遍；两份特征相差不超过容差 {{L prelabel41.py | need(worst <= tol[1] and unequal == 0, 'second_context')}}；N4 的定义 {{L prelabel41.py | 'N4_definition')}}；窗数、动作数、次序行数 {{L prelabel41.py | == doc['counts'][1], 'counts')}} | 四本账本 | 每窗一份替身真值 | 账本有一个字节不对、容差签得太紧；打开前 | 这一颗的那一遍；容差要改就得重签 | 真账本预跑 |
| 12 | 用替身真值把整段统计算到底，毫米容差收紧到十分之一 {{L prelabel41.py | Nowhere(), (tol[0] / 10, tol[1]))}}；C 必须走到，不许剩一份没写成 {{L prelabel41.py | 'stage_on_the_stand_in')}} | F 再读两遍，C、O、O_CERT 再读一遍 | 两条通道的差 | 两条通道对不上；打开前 | 同上 | 真账本预跑 |
| 13 | 写 `PRELABEL_<颗>.json` {{L prelabel41.py | c.whole(r.path('PRELABEL', seed), wire(out))}}；父进程写 `EXIT_` {{L parent41.py | put(r.admin / ('EXIT_%s.json' % name)}}，三份都在才算这一步完成 {{L parent41.py | 'step_left_no_receipt')}} | — | 三份回执，正式读取要核 | 盘满；打开前 | 这一颗的那一遍 | 真账本预跑 |

### 乙　06 起跑，到花掉那一刻

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 14 | 会话先看六件事：放行期、别人的读盘、空间和内存、处理器、没有刹车、共用访问日志里“开始”那一行已经写好；`P 20261006`，放行件整套再核一遍 | 同第 4、5 步 | `START_20261006_01.json` | 同第 4、5 步，外加放行期已过 {{L parent41.py | rel = c.release(path, expected)}}；已有父进程；`ACCESS_20261006` 已在时，这条命令只收尾或被拒，不会再读；打开前 | 无；过期要重签、换目录、重跑免标签那一遍 | 命令：241 的 60 窗；六件事没有照着走过 |
| 15 | 起这一颗的进程。父进程没了，它自己接着跑 {{L parent41.py | start_new_session=True}} | — | 独立的进程 | 起不来；打开前 | 无 | 241 的 60 窗；父进程死掉：定稿只在本机，第一版在 241 上走过 |
| 16 | 这一颗再核放行件，占住自己的锁 {{L seed41.py | alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')}}；`ACCESS` 必须还没有 {{L seed41.py | need(not r.path('ACCESS', seed).exists(), 'attempt_consumed')}}；三份免标签回执必须是这份放行件的 {{L seed41.py | 'prelabel_receipt')}} | 回执 | 锁 | 任一不符；打开前 | 无 | 241 的 60 窗 |
| 17 | 剩余空间至少 5 GB {{L seed41.py | need(c.free_gb(r.root) >= ROOM_GB, 'room_on_disk')}}，空着的内存至少 16 GB {{L seed41.py | need(c.available_gb() >= MEMORY_GB or rel.mode == 'made-up', 'memory')}} | — | — | 不够；备用盘的空间程序不问，要会话自己看；打开前 | 无 | 够的那一面：241 的 60 窗；空间不够就拒没跑过。**内存那一条在造数模式里跳过，没有一次真的由它决定过**（二-19） |
| 18 | 名册、历史、账本清单、改正表、抽签，名册要和回执里的一样 {{L seed41.py | 'roster_changed')}}；建这一颗的记录目录，备用盘上也建 {{L seed41.py | r.records(seed, spare).mkdir(mode=0o700, exist_ok=True)}} | 同第 9、11 步 | 都在内存 | 同第 9、11 步；打开前 | 无 | 前半真账本预跑（同样的函数）；整步 241 的 60 窗 |
| 19 | 整段统计开头的检查，建 F 日志并写第一行 {{L staged_r11.py | jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)}}。**这时还没有问标签源** | 登记的投影文件、放行件里的摘要 | `stage_01/F.unsealed`，只有一行；在第 19 到 22 步被拒后再起，就是 `stage_02`，旧的留着 | 形状不符、盘写不进；打开前 | 无 | 241 的 60 窗；检查那一半真账本预跑 |
| 20 | F 的第一窗来要真值，才去问标签源 {{L common41.py | held[:] = truth()}}：绑定、文件在不在、解码程序，整套再问一遍 {{L seed41.py | self.source.ready()}} | 同第 10 步 | 解码程序在内存 | 同第 10 步；打开前 | 无 | 241 的 60 窗，造的文件 |
| 21 | 最后一次看放行期，只对 06 {{L seed41.py | need(self.seed != c.SEEDS[0] or time.time_ns() < doc['expires_ns'], 'not_valid_now')}}；从这里起不理会挂断、中断、终止三种信号 {{L seed41.py | signal.signal(getattr(signal, s), signal.SIG_IGN)}} | 时钟 | — | 过期；打开前 | 无，后果同第 14 步 | 241 的 60 窗；这一处过期就拒的那一支没跑过（不花）；信号没有测试（二-13） |
| 22 | **写 `ACCESS_20261006.jsonl`，06 从这里起算花掉** {{L seed41.py | put(r.path('ACCESS', self.seed), wire(dict(}} | — | `ACCESS` | 写不成，程序把半份改名放到一边 {{L store41.py | aside(p) ## 2}}，标签没开，不算花掉；若连改名也失败，文件留着，下次起跑会当成花掉了 | 正常：从这里到第 32 步，进程死掉就丢 06 | 241 的 60 窗；写一半断掉、改名放到一边，只在本机单独试过这个函数；断在 `ACCESS` 这一份上、改名也失败，都没跑过（二-25） |

### 丙　标签打开以后，到这一颗保住

这一段最要紧。“要人”指程序停住写 `HOLD`，进程活着，标签还在内存里。

| 步 | 做什么（进程，文件:行） | 读什么 | 留给下一步 | 会在哪里失败；标签打开前还是后 | 失败丢什么 | 哪次跑过 |
|---|---|---|---|---|---|---|
| 23 | 逐个读 5,858 个场景文件，核摘要，按名册次序 {{L labels41.py | valid, y = self.again(self.window, r)}}。偶然读不出，每窗最多读 10 次，每颗最多重试 60 次 {{L labels41.py | if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable':}} | 5,858 个场景文件 | 真值只在内存 | 一个文件的字节不对，那一窗不再试，但程序会把其余各窗看完才整个拒绝，`HOLD` 的 `windows` 写明几窗、哪个词、哪一行（第 24 到 27 步同样）；同一个文件约半分钟都读不出，也只算这一窗被拒；内存连着十次不够，当场停下；**打开后** | **06 没了**。标签没有读全，只给 `end` {{L seed41.py | ('stage', 'end') if self.truth.scanned is not None else ('end',)}} | 241 的 60 窗，造的文件。真文件：没跑过（二-1、二-6、二-7） |
| 24 | 解包一个场景，核它是不是这一窗 {{L labels41.py | need(scene['id'] == meta['scenario_id'] == sid}} | 场景 | — | 解不开、编号不符、本车不在场景里或编号不对；**打开后** | **06 没了** | 同上（二-2） |
| 25 | 每个物体的七栏状态，每个至少 81 步 {{L labels41.py | need(len(a) >= STEPS, 'label_time')}} | 场景里全部物体 | — | 有一个物体短于 81 步，哪怕不是名册里的；**打开后** | **06 没了** | 同上（二-3） |
| 26 | 和模型吃进去的历史逐项比：本车第 20 帧的状态逐位相同 {{L labels41.py | need(np.array_equal(c[0].astype(np.float32), r['center']), 'label_frame')}}，前 21 帧的时间逐位相同 {{L labels41.py | np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')}}，有效位相同，过去的坐标相差不超过 0.0001 {{L labels41.py | need(off <= NEAR, 'label_frame')}} | 场景、历史 | 坐标系核过 | 有一窗不符；**打开后** | **06 没了** | 同上（二-4） |
| 27 | 本车以后三十帧都有效、都是有限数 {{L labels41.py | need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')}}；时间不在 0.1 秒格子上的只计数 {{L labels41.py | future_off_the_grid=self.fit['future_off_the_grid']}} | 同上 | 每窗 30 个点 | 有一窗有一帧无效，或有效位不是 0 和 1；**打开后** | **06 没了** | 同上（二-5） |
| 28 | 全部读完，窗数对，**在内存里**记下“标签读全了”，`.out` 印一行 `labels scanned` {{L seed41.py | self.scanned = y}}。**从这里起，停住时才给 `stage`** | — | 真值在内存 | —；打开后 | 进程死掉仍丢 06 | 241 的 60 窗 |
| 29 | 标注文件：核摘要，拆记录，逐条解码 {{L labels41.py | for data in framed(self.again(self.files.get, a['path'], a['sha256'])):}}；编号对不上物体的只计数 {{L labels41.py | unresolved=len(good) - len(chosen) + len(bad))}}；读完在 `ACCESS` 补一行又要过几次 {{L seed41.py | f.write(b'\n' * torn + wire(dict(at=c.clock(), **n)))}} | 标注文件 | 每窗选中的编号 | 摘要不对、读不出、内存不够、格式不对；**打开后** | 要人。这时 `ACCESS` 里会写 `label files not read to the end`，其实场景文件已经读全 {{L seed41.py | label files not read to the end}}，**以 `HOLD` 给不给 `stage` 为准**。5,858 窗的真值还在内存里，**不要回 `end`**。前三种能救：读不出、内存不够，等盘和内存好了，我的会话马上回 `stage`，同一处只回一次；摘要不对，先把登记时的那个文件放回，再由负责人本人回 `stage`。程序会从盘上重读标注文件 {{E records/final32/labels_try42.txt | the annotation file, asked for and noted: another digest once, then ordered again}}。只有摘要对而格式读不通，才等于丢 06 | 241 的 60 窗，造的标注，真的解码程序。真标注：没跑过（二-8） |
| 30 | F 和 O 逐窗读，解码，对真值算误差，写进 F 日志 {{L staged_r11.py | fbase.append(jf.row(m,a,y,o,v))}}；读完核窗数、动作数，封存 F {{L staged_r11.py | receipts['F']=jf.close(binding.counts)}} | F、O 两本账本 | `F` 封存；真值在内存 | 账本偶然读不出（这里不自动重试）；盘满，连封存以后往 `STORE_` 记的那一行也写不进，F 就退回 `.unsealed` {{L store41.py | A record that is sealed stays. One whose log line failed goes back under the other name.}}；逐窗统计里的核对不过（有限数，两种平均相差不过 1e-9 毫米 {{L fit29/statistics_core.py | assert abs(vals[2]-float(np.maximum(maxima,0).mean()))<=1e-9}}），替身真值下三颗全过，**真不过就和第 31 步的核对不过一样，回 `stage` 没有用**；**打开后** | 要人，`stage` 从内存里的标签重来；F、O 的分片内容坏了，要趁进程活着把原样的放回去再回 `stage`，放不回就没了；进程死掉丢 06 | 真账本预跑，但不落盘；落盘：241 的 60 窗，第一版全规模，账本都是现造的（二-14） |
| 31 | 可用性检查 {{L fit29/native.py | gate=lib.items.usability_gate(stats)}}。过了：N6、S 和各臂的拟合；F 再读一遍，由另写的一套重算，**离散的选择必须完全相同，数值在容差以内** {{L fit29/independent.py | check(np.array_equal(observed.acted[key],reference['acted'][arm]))}}{{L fit29/independent.py | np.all(np.abs(value-expected)<=eps))}}；S0 误差的两份算法逐位相同 {{L staged_r11.py | need('F' in receipts and np.array_equal(np.asarray(fbase)[:,0],err))}} | F 账本再读一遍 | 拟合结果 | 两套对不上，不只比策略和增益：阈值、训练表 W3 {{L fit29/independent.py | ref['W3']=check_train(}}、供体抽签 {{L fit29/independent.py | check(list(donor_draws(keys,lex,j0,speeds,seed))==result.placebo[1])}}、W1 = W4 + W2 等八条恒等式 {{L fit29/dual.py | for x,y in ((w3,t),(w4,n6-b),(w2,s-n6),(w1,s-b),(w1,w4+w2),(b+w4,n6),}} 都在这一段；**拟合程序自己有一条上限：本进程内存超过 12 GB 就停** {{L fit29/cl298_core.py | if g is not None and g > RSS_LIMIT_GB:}}，实测一套最多 5.8 GB，机器空着多少管不了它；F 第二遍读不出（不自动重试）；内存不够；**打开后** | 停下都写 `stage_failed`。**看 `fault` 里的 `category` 和 `kind`，不要看 `where` 里有哪个文件名**：`where` 是整条调用链 {{L common41.py | where=where[-12:])}}，读 F 时出的任何事都带着 `main.py`，第二遍还带着 `independent.py`。（1）`file_unreadable`、`OSError`、`MemoryError`：能救，回 `stage` 从内存里的标签整段重来。（2）`file_digest`、`file_changed`：先把原样的分片放回，再回 `stage`，能救。（3）`ResourceStop`：过了 12 GB，可以回一次 `stage`，同一处再停就报。（4）`category` 是 `none` 而 `kind` 是 `ValueError`、`AssertionError` 一类：核对不过，同样的数再算还是同样的结果，F 已封存也没有程序能从它接着算，**等于丢 06**。分清以前谁都不要回 `end` | 真账本预跑，替身真值；真值：没跑过（二-9、二-10）。没过那一支：241 的 60 窗里 08 就是没过的那颗（二-12） |
| 32 | **写 `F_product` 并封存，06 从这里起算保住** {{L staged_r11.py | keep(out,private,'F_product',lambda:product_record(out,draws))}} | — | 主结果 | 盘写不进：原处试两次 {{L staged_r11.py | """Two tries, each under a name not used before in this process. True: it is sealed."""}}；还不成，**程序先照常做完其余记录和整遍 C**（C 和 O_CERT 约 58 GB，盘闲时光读约 10 分钟，屏幕上不会为此停下），然后才在同一块盘换个目录再试两次，再到备用盘试两次 {{L seed41.py | self.finish(out, spare=bool(self.r.spare) and tries % 2 == 1)}}；还不成写 `HOLD records_open`；**打开后** | 这中间 `F_product` 一直没有封存，进程死掉仍丢 06。停住时只能回 `finish` 或 `end`，**回 `finish`**。先看 `HOLD` 的 `unrecorded`：是 `OSError`，就是盘的事，**人回的第一个 `finish` 还写在原来那块盘，第二个才写到备用盘**，第一个又停下不等于没救；是别的名字，就是这份记录算不出来，再回也没有用，报负责人 | 241 的 60 窗，含写失败；全规模：第一版（二-14） |
