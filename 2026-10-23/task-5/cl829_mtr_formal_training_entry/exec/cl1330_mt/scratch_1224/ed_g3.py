from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
edit('DRAFT_DELIVERY_20261224.md',
 ('三颗都通过，退出码都是 0，用了 9.28 小时，单个进程内存最高 5.5 GB [C75]。','三颗都通过，退出码都是 0 [C81]，用了 9.28 小时 [C75]，单个进程内存最高 5.8 GB [C87]。'),
 ('1.5e-11 毫米和 2.8e-14，都不到容差的百分之一 [C58]。容差照派发写进了放行草稿。这是用替身目标量的，不是真标签。',
  '以毫米计的几项最大 1.5e-11 毫米，特征 2.8e-14，都不到容差的百分之一 [C87]。**只有 N6 门槛这一项按字面不过：** 它的单位是米，最大差 7.3e-12 米，合 7.3e-9 毫米，不小于 1e-9 毫米 [C86]。照补充一，放行草稿里容差那两格空着，请主线总表在签字前定。我建议仍用派发的数，理由在第二节。'),
 ('解除科学锁的文件、您的首读批示和放行期。放行草稿里只剩这六个空格 [C04]，其余各栏和预跑用的那份逐栏比过 [C79]。',
  '解除科学锁的文件、您的首读批示、放行期，和容差那两格。放行草稿里只剩这八个空格 [C04]。和预跑用的那份逐栏比过：程序、账本、输入、表和条件都相同；不同的是运行名、目录，以及正式读取才有的标签源、登记和访问日志几栏，这几栏预跑没有走过 [C79]。'),
 ('**三颗都通过，退出码都是 0** [C58]。','**三颗都通过，退出码都是 0** [C81]。'),
 ('|5433 MB|','|5433 MiB|'),('|5323 MB|','|5323 MiB|'),('|5541 MB|','|5541 MiB|'),
 ('内存合计最多 16.3 GB，一共读了 892 GB。','内存合计最多 17.1 GB [C87]，一共读了 892 GB。\n- “读盘时的速度”是单个进程只算读取那一刻的速度，当时三个进程同时在读。连停顿一起算，三颗合计每秒 27 MB。'),
 ('把我压在每秒 3 MB [C59]。\n','把我压在每秒 3 MB [C83]。\n'),
 ('- 三颗里最大的是 1.5e-11 毫米和 2.8e-14，都小于容差的百分之一（1e-9 毫米、1e-12）[C58]。所以放行草稿照派发写 1e-7 毫米和 1e-10。\n',
  '- 以毫米计的几项最大 1.5e-11 毫米，特征最大 2.8e-14，都小于容差的百分之一（1e-9 毫米、1e-12）[C87]。\n'
  '- **N6 门槛按字面不小于。** 它是三十帧相加的米数。三颗的差合 7.3e-9、4.7e-9、3.8e-9 毫米，都大于 1e-9 毫米；摊到每帧，最多 2.4e-10 毫米 [C86]。补充一写明有一项不小于就空着，所以草稿里容差那两格空着，请主线总表定。\n'
  '- **我建议仍用派发的 1e-7 和 1e-10。** 程序不换单位，直接拿 7.3e-12 和 1e-7 比，也就是这一项的容差其实是 1e-7 米；量到的差离它还有一万三千多倍 [C88]。`independent.py` 和 Wayformer 首读的那份逐字节相同，那边也是这样比的 [C22]。\n'),
 ('每颗正式读取要读约 182 GB 账本，这是预跑实际读的量减去第一遍；读盘按每秒 94 MB 算，这是 S5 也在读时量到的，见第三节；计算用时取 12-23 整套规模的试跑，',
  '每颗正式读取要读约 182 GB，其中账本约 170 GB，其余是各窗的输入 [C89]，这是预跑实际读的量减去第一遍；读盘按每秒 94 MB 算，这是一个进程单独读、连核摘要在内量到的，当时 S5 也在读，见第三节；计算用时取 12-23 第一版程序整套规模的试跑，'),
 ('读标签文件的时间，没有量过。盘上','读标签文件的时间，没有量过；06 看完到起 07 之间的等待。盘上'),
 ('其余 67 个是日志和状态标记，','其余 67 个是日志、状态标记、核对回执和摘要表，'),
 ('走完以后，看守说明只加了绑核那几句，并把首读的目录改名为 `mtr_womd_first_read_run1`；用改后的说明在本机又走了一遍，也都对 [C80]。原来定的 `mtr_womd_first_read_1` 在 241 上已经放着第一版作废的程序，撞名容易起错。',
  '\n\n**中午用定稿的说明又走了一趟**，因为早上那一趟以后加了绑核、改了首读的目录名、补了几句：起父进程用的是说明里命令块的头两行，绑核那一句确实管住了父进程和它起的那一颗，26 项都对 [C80]。首读的目录现在叫 `mtr_womd_first_read_run1`。原来定的 `mtr_womd_first_read_1`，在 241 上已经放着第二版较早、已作废的一稿，撞名容易起错。新目录要到真读前才建，所以这个名字本身没有真跑过。\n\n241 上的定稿程序在 `/home/thsxw/mtr_womd_first_read_4/code`，就是放行草稿里的 `code_root`；`_1`、`_2`、`_3` 是较早的稿，不用。'),
 ('查看脚本和回话脚本今早又改过，看守说明重写过，所以另走了一趟：','查看脚本和回话脚本今早又改过，看守说明重写过，所以早上另走了一趟：'),
 ('预跑的启动脚本会先核这一点，不同就不起。','预跑的启动脚本起跑前核过这一点，相同才起的。'),
 ('差在写进去的时间 [C49]；\n','差在写进去的时间 [C49][C85]；\n'),
 ('同一件事不重复报。\n\n删除脚本','同一件事不重复报。\n\n**中午填进去的几处，又请人单独核了一遍：** 第二、三节，S5 的几个数，绑核和改目录名，还有放行草稿。29 条发现，反驳后 27 条成立，都已改 [N02]。用原始回执重算，填进去的数没有算错的。最要紧的是 N6 门槛的单位：我原来按不换单位的数比，写成了“都不到百分之一”，容差也填上了；现在改成空着。放行草稿的八个空格填上假值以后，正式的放行检查在本机能走通；服务器上的文件在不在、摘要对不对，本机核不了。\n\n删除脚本'),
 ('请照发。每停一次要另说一句|','请照发。每停一次要另说一句。**比您定的分工多三处限制，都是我加的，请您定：** 标签文件的摘要被拒时，我的会话不回 `stage`；`finish` 同一处回过两次还缺，就先报您；剩余空间不到 5 GB 时哪个词都不回，先报您|'),
 ('|定稿后用脚本重核，两条都成立 [C22]|','|定稿后用脚本重核，两条都成立：`independent.py` 只引入四个外部模块；它与 Wayformer 首读的那份逐字节相同 [C22]。所以空白、打乱、植入那三份免做|\n|五　给主线总表的一页|这份核对通过以后就写|'),
 ('过期还没有开，程序拒绝，不花标签|','过期还没有开，程序拒绝，不花标签，但要重签放行件、换运行目录、把免标签那一遍重跑。**定期限时请留宽**，那一遍这次用了 9.28 小时；预跑那份给的是 72 小时|'),
 ('241 上在跑的 S5 是别的任务。','那时在 241 上跑的 S5 是别的任务。'),
 ('更早的 00:28 量过三对，结果不齐：','更早的 00:28 量过三对，结果不齐（这一条和下一条量的是处理器占用，和“没有在等”不是同一个量，核被别人占满时它也会掉）：'),
 ('S5 只有 28% [C48]。','S5 只有 28% [C48]。当时别的用户的编译也占着核，所以不全是读盘造成的。'),
 ('00:26 起，我的程序都挪到 8 到 23 号核。','00:26 起，我做计算和读盘的程序都挪到 8 到 23 号核；预跑的三个外壳进程漏了，它们几乎不占处理器，10:51 才一并绑上。'),
 ('  - 现在的做法：一个小程序','  - 后来的做法：一个小程序'),
 ('平均有 84.4% 的时间没有在等 [C59]。我压在每秒 3 MB 的那 3.86 小时，它也只有 69.6%，那时多半另有原因。',
  '平均有 84.4% 的时间没有在等 [C84]；我压在每秒 3 MB 的那 3.86 小时里是 69.6% [C83]。**其中最后一小时（10:38 到 11:37），三个进程里有一个一直没有用处理器**，小程序把它当成在等，就一直压着我。去掉这一小时，两个数是 87.4% 和 73.0% [C90]。'),
 ('11:37:40 起，它的三个进程都不在了。','11:37:40 起，它的三个进程都不在了。是跑完还是中断，那一个进程是做完了还是卡住了，我都没有查。12:08 看过一次：我的搬运、预跑和刹车都已结束。'),
 ('今早往 241 发 60 窗测试时路径写错一次，建目录之前','今早往 241 发 60 窗测试时路径写错一次（本机的 Git Bash 把 Linux 路径改写成了 Windows 的），建目录之前'))
edit('make_delivery42.py',
 ("C80=('line', R / 'records/watch42/walk_pc_run1.txt', 'failed=0')",
  "C80=('line', SITE / 'b11_watch.txt', 'checks=26 failed=0'), C81=('line', R / 'records/final_numbers/dress_numbers.txt', 'prelabel rc 0'), C83=('line', R / 'records/final_numbers/time_numbers.txt', 'at 3 MB/s: 3.86 h'), C84=('line', R / 'records/final_numbers/time_numbers.txt', 'S5 ran or ready 84.4 %'),\n"
  "        C85=('line', SITE / 'b07_b08_look1.txt', 'same rc 0'), C86=('line', R / 'records/final_numbers/unit_numbers.txt', '20261006 threshold N6: 7.3e-12 m'), C87=('line', R / 'records/final_numbers/unit_numbers.txt', 'peak of one process 5.8 GB'),\n"
  "        C88=('line', R / 'records/final_numbers/unit_numbers.txt', '13634'), C89=('line', R / 'records/final_numbers/unit_numbers.txt', '170.3 GB are ledgers'), C90=('line', R / 'records/final_numbers/unit_numbers.txt', 'without the time from 10:37:48 on')"),
 ("C58=('line', R / 'records/final_numbers/dress_numbers.txt', 'fits and features below a hundredth, compared here: True'), ","C58=('line', R / 'records/final_numbers/unit_numbers.txt', 'largest of what is in mm: 1.5e-11, below 1e-9 mm: True'), C82=('line', R / 'records/final_numbers/unit_numbers.txt', 'largest of the features: 2.8e-14, below 1e-12: True'), "))
edit('DRAFT_DELIVERY_20261224.md',('以毫米计的几项最大 1.5e-11 毫米，特征 2.8e-14，都不到容差的百分之一 [C87]。','以毫米计的几项最大 1.5e-11 毫米 [C58]，特征 2.8e-14 [C82]，都不到容差的百分之一。'),
 ('都小于容差的百分之一（1e-9 毫米、1e-12）[C87]。','都小于容差的百分之一（1e-9 毫米、1e-12）[C58][C82]。'))
edit('make_page42.py',
 ("    assert c.rstrip().splitlines() and 'RESULT: PASS' in c, 'no pass beside ' + p.name\n",
  "    assert 'RESULT: PASS' in c and H(p) in c and '{{' not in p.read_text('utf-8'), 'no pass beside it for this very file: ' + p.name\n"),
 ("assert d['code'] == code\n","assert d['code'] == code\nlisted = R / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json'                # the list itself, so that its digest can be taken again by anybody\nif not listed.exists():\n    listed.write_bytes(wire(code))\nassert H(listed) == pin\n"),
 ("'80 个文件，清单的摘要 `%s` [C05]。清单在放行草稿的 `code` 一栏里。' % pin","'80 个文件。清单是 `%s`，SHA-256 `%s` [C05]，和放行草稿 `code` 一栏的内容相同。' % (at(listed), pin)"),
 ("'两套拟合的最大差（毫米）和两份特征的最大差 [N02]：'","'两套拟合的最大差（N6 门槛是米，其余是毫米）和两份特征的最大差 [N02]：'"),
 ("'|种子|N6 门槛|S 门槛|C|W1|W2|W4|特征|'","'|种子|N6 门槛（米）|S 门槛（毫米）|C（毫米）|W1（毫米）|W2（毫米）|W4（毫米）|特征|'"),
 ("'- 都小于容差的百分之一（1e-9 毫米、1e-12）：%s。' % ('是，草稿里照派发写了 1e-7 毫米和 1e-10' if all(x[s]['below_a_hundredth'] for s in x) and not open_ else '**不是，草稿里那两格空着，请重定**'),",
  "'- 以毫米计的几项和特征，都小于容差的百分之一（1e-9 毫米、1e-12）。**N6 门槛按字面不小于：** 它是三十帧相加的米数，最大差合 %s 毫米。照补充一第三节，草稿里容差那两格空着，**请您在签字前定** [C08]。' % e(big),\n     '- 执行端建议仍用派发的 1e-7 和 1e-10：程序不换单位，直接拿 %s 和 1e-7 比，离它还有一万倍以上。' % e(big / 1e3),"),
 ("     '- N6 的投影和门槛是三十帧相加、以米为单位的量，不是毫米；程序用同一个容差比。', '',\n","     '',\n"),
 ("'`independent.py` 一个字节没有改，只引入 hashlib、math、itertools、numpy；主拟合的","'两条都成立 [C06]：`independent.py` 只引入 hashlib、math、itertools、numpy，不引入包里任何文件；它与 Wayformer 首读的那份逐字节相同。所以空白、打乱、植入那三份免做。主拟合的"),
 ("都与它比，不符就拒。都成立 [C06]。'","都与它比，不符就拒。'"),
 ("open_ = [z for z in d['science']['tolerance'] if z == r.OPEN]\n","assert d['science']['tolerance'] == [r.OPEN, r.OPEN]\nbig = 1e3 * max(x[s]['apart_mm']['threshold_N6'] for s in x); rest = max(x[s]['apart_mm'][q] for s in x for q in ('threshold_S', 'C', 'W1', 'W2', 'W4'))\nassert big >= 1e-9 > rest and max(x[s]['apart_feature'] for s in x) < 1e-12\n"),
 ("m = O.parent / (O.name + '_manifest.txt')\nm.write_text('files 80 digest %s\\n' % pin, 'utf-8', newline='\\n')\n","units = R / 'records/final_numbers/unit_numbers.txt'\n"),
 ("t += ['C05 | line | %s | 1 | contains \"%s\"' % (at(m), pin),","t += ['C05 | sha | %s | %s' % (at(listed), pin), 'C08 | line | %s | 1 | contains \"7.3e-09 mm\"' % at(units),"))
