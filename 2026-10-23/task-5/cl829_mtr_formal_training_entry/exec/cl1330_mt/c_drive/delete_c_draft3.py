"""Removes the test folders that the MTR WOMD (241) session left in its own scratch folder on C:, the entries of 10 MB and more of LEFT_MTR-WOMD-241_20261224_r2.md.
Written 2026-12-24. NOT TO BE RUN before the owner has read it and has said so; then once.

  delete_c.py check                                    looks at everything, removes nothing, writes nothing
  delete_c.py delete <SHA-256 of this file> <file with the owner's words>

What it holds to
  1  Every path stands below, letter by letter. No pattern is expanded. A path must be written exactly as Windows resolves it, lie inside BASE, be no link itself and have none above it.
  2  Links (junctions and symbolic links) are never followed. In a folder that goes, the link itself is removed. A link that leads out of BASE stops everything before anything is removed.
  3  The number of files, folders and links and the bytes of every entry must be what was counted when this file was written; otherwise something was changed since, and it stops.
  4  The copies on D: of what is worth keeping are read first and compared with their manifest; otherwise it stops.
  5  Before and after: the entries that are there, the files in BASE inside and outside of the entries, the free space of C:. What is not in the list must be the same afterwards.
  6  Once: the receipt is created exclusively before the first removal; if it is there, the script refuses.
Exit 0 all well; 1 stopped, nothing removed; 2 removed, but something is left or not as it should be: see the receipt."""
import json
import os
import shutil
import stat
import sys
import time
from hashlib import sha256
from pathlib import Path

BASE = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
KEPT = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\from_c_1224'      # the folder with the copies on D: and its MANIFEST.tsv
KEPT_SHA = '3335e8d389c225f60b6791860e11615608a511443b93dd967088961fe20f4916'
RECEIPT = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\c_drive\DELETE_RECEIPT.jsonl'
# path, files, folders below it, links, bytes
ENTRIES = [
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\makeup41', 3324, 328, 0, 4395947084),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\run41\v2', 47752, 7403, 0, 3913064929),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\run41\v3', 1155, 99, 0, 1545528870),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\review41d', 4610, 486, 0, 1114486877),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10', 12979, 1461, 0, 1068096922),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_t2', 12967, 1460, 0, 1066870439),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_t1', 10684, 1196, 0, 973221103),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\review41', 13307, 2339, 0, 872283497),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\review26', 24403, 3891, 1, 823913606),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\final26_a', 2017, 679, 3, 696444783),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff9_t4', 8478, 1089, 0, 691015399),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff9_t2', 7931, 938, 0, 677105641),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\final26_e19b', 772, 119, 0, 577118290),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff8_try', 8174, 1101, 0, 563067557),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\run41\data_ppp', 385, 32, 0, 547714787),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\run41\data_prp', 385, 32, 0, 547714787),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\run41\data_rrr', 385, 32, 0, 547714787),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\review41e', 1347, 204, 0, 538075945),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff9_try', 5409, 568, 0, 531321725),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff8', 6671, 909, 0, 525764628),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_rev2', 6996, 786, 0, 440895577),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff8_rev1', 853, 125, 0, 435743099),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff7', 4210, 536, 0, 350345206),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\t40', 3683, 342, 0, 344950070),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\run41\gen60', 3950, 809, 0, 320438766),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\ledger41_meet2', 148, 14, 0, 214981937),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff7_rev1', 10882, 1941, 0, 152368747),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_rev3', 1511, 147, 0, 150479230),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\ledger41_perf', 23, 9, 0, 133278930),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff5', 1785, 244, 0, 131858349),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_big', 57, 10, 0, 131156486),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff8_rev2', 59, 4, 0, 129454910),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff6', 1752, 241, 0, 128206331),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1g', 2043, 330, 1, 127159102),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_rev1', 1322, 119, 0, 122571699),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\tq', 1653, 556, 5, 122363435),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\ledger41_try3', 1081, 352, 1, 120048270),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\ledger41_try2', 1067, 348, 1, 118662251),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\ledger41_try1', 1067, 348, 1, 118660559),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\big3', 48, 8, 0, 114230649),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1f', 1498, 261, 1, 96653707),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\g1', 1683, 261, 1, 92558800),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\g3', 1593, 245, 1, 87474067),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\t40b', 3750, 473, 0, 80677937),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1c', 1286, 213, 1, 76904488),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\kf', 1131, 193, 1, 76369111),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\kg', 1046, 169, 1, 76137042),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\g2', 1046, 169, 1, 76134286),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1d', 1029, 172, 1, 76079596),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\kd', 1029, 172, 1, 76047188),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ke', 1414, 206, 1, 72684414),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c8', 1038, 162, 1, 71344440),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\review41h', 1513, 726, 0, 69483323),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff4', 998, 174, 0, 68094848),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\g4', 1338, 195, 1, 67604410),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c4', 1093, 157, 1, 66840474),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\kc', 1066, 178, 1, 66617617),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c6', 960, 140, 1, 61734276),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c5', 922, 148, 1, 61412188),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1e', 1141, 158, 1, 57545586),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i7', 839, 121, 1, 56676261),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i4', 835, 120, 1, 56640233),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i3', 827, 120, 1, 56627258),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff6_rev2', 707, 93, 0, 56163036),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i1', 722, 109, 1, 56009193),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i2', 722, 109, 1, 56009193),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c2', 681, 105, 1, 55885607),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1b', 907, 114, 1, 51974569),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\kb', 907, 114, 1, 51936085),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i6', 730, 106, 1, 51599800),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c9', 823, 121, 1, 51582034),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c7', 823, 121, 1, 51582027),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\o1a', 773, 93, 1, 46791644),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ka', 773, 93, 1, 46755065),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c3', 769, 94, 1, 46731515),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\i5', 600, 91, 1, 46220466),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff7_rev2', 628, 68, 0, 41731465),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_gpu', 392, 68, 1, 40661896),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\c1', 392, 68, 1, 40599267),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\p2n1', 536, 76, 1, 36491784),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pn2', 504, 74, 1, 36338590),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\p2n0', 478, 71, 1, 36264061),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pn3', 478, 72, 1, 36243108),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\p2n4', 465, 72, 1, 36202687),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3n4', 467, 73, 1, 36184386),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3n1', 464, 71, 1, 36183523),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3n2', 464, 71, 1, 36183516),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pn5', 465, 73, 1, 36181708),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2n1', 464, 71, 1, 36181456),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3n0', 462, 71, 1, 36173498),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3n3', 462, 71, 1, 36173470),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2n0', 462, 71, 1, 36171431),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3n5', 447, 72, 1, 36112997),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2n4', 449, 72, 1, 36112021),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2n5', 447, 72, 1, 36111134),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2n3', 444, 70, 1, 36101105),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2n2', 444, 69, 1, 36101097),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\m2', 387, 64, 1, 35846747),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\m3', 386, 64, 1, 35846745),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\m1', 386, 65, 1, 35846731),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\m4', 386, 65, 1, 35846721),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_driver', 314, 58, 1, 35718210),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_driver', 314, 58, 1, 35691944),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_stage', 311, 58, 1, 35691149),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_diag', 314, 58, 1, 35676345),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_ram', 316, 59, 1, 35665780),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_stage', 311, 58, 1, 35664884),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3diag', 314, 58, 1, 35650525),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2diag', 314, 58, 1, 35650090),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_diag', 312, 58, 1, 35648628),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\m5', 333, 62, 1, 35645206),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\m6', 333, 63, 1, 35645206),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_ram', 316, 59, 1, 35639514),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_clean', 294, 57, 1, 35626764),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_clean', 294, 57, 1, 35602613),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\final26_ch1', 777, 171, 1, 34702578),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\final26_cf4', 520, 54, 0, 34084052),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\try38', 705, 316, 0, 32908934),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff3', 549, 110, 0, 31834935),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\review41g', 1717, 317, 0, 30680847),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\dress_e', 389, 55, 0, 30661846),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff1_review', 236, 62, 0, 29507682),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\dec_24874', 432, 42, 0, 29253978),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pn1', 309, 63, 1, 28261224),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\lab_25015', 164, 120, 0, 28052047),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\tr_r3', 1710, 139, 0, 27598908),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\transfer_try_22941', 1710, 139, 0, 27598880),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\transfer_try_22280', 1710, 139, 0, 27595766),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\transfer_try_22129', 1709, 139, 0, 27595218),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_produce', 236, 55, 1, 25428776),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pn4', 270, 59, 1, 25426420),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\s_produce', 236, 55, 1, 25402515),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ps_gpu', 180, 50, 1, 25167306),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pn0', 185, 50, 1, 25105927),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff10_t2_big', 57, 10, 0, 23735577),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff9_rev1', 270, 60, 0, 22837572),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff2', 194, 46, 0, 22297590),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\dress_c', 245, 41, 0, 22076145),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\dress_b', 205, 41, 0, 15193184),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\t42', 126, 18, 0, 14021274),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff1', 118, 32, 0, 13431014),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pfcase', 6157, 63, 1, 10931219),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3fcase', 6123, 62, 1, 10796125),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2fcase', 6123, 62, 1, 10794874),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3fdiag', 6049, 55, 1, 10513911),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2fdiag', 6049, 55, 1, 10513476),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pfdiag', 6049, 55, 1, 10498091),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3fok', 6051, 56, 1, 10483116),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2fok', 6051, 56, 1, 10482681),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\f_gpu', 6051, 56, 1, 10482679),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pfok', 6051, 56, 1, 10467295),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\pfclean', 6029, 54, 1, 10448467),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r2fclean', 6006, 50, 1, 10378085),
    (r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\r3fclean', 6006, 50, 1, 10378085),
]


class Stop(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Stop(why)


def long(p):
    """The same path in the form that takes more than 260 letters and that Windows does not rewrite."""
    return p if p.startswith('\\\\?\\') else '\\\\?\\' + p


def short(p):
    return p[4:] if p.startswith('\\\\?\\') else p


def same(p):
    return os.path.normcase(short(p))


def inside(p, base):
    p, base = same(p), same(base)
    return p != base and p.startswith(base + '\\')


def kind(p):
    """dir, file or link, by the entry itself. Anything else that Windows would lead elsewhere stops."""
    s = os.lstat(long(p))
    if s.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        need(s.st_reparse_tag in (stat.IO_REPARSE_TAG_SYMLINK, stat.IO_REPARSE_TAG_MOUNT_POINT), 'a reparse point of another kind: ' + short(p))
        return 'link', s
    if stat.S_ISDIR(s.st_mode):
        return 'dir', s
    need(stat.S_ISREG(s.st_mode), 'neither folder nor file: ' + short(p))
    return 'file', s


def aim(p):
    """What the text of a link names, whether that is there or not."""
    t = os.readlink(long(p))
    s = short(t)
    need(s[1:3] == ':\\' or s == t and not t.startswith('\\'), 'a link that leads to a volume or a share: %s -> %s' % (short(p), t))
    return os.path.normpath(s if s[1:3] == ':\\' else os.path.join(os.path.dirname(short(p)), s))


def leads(p):
    """Every place on the way of a link: what it names, what each further link on that path names, and the end; also when the end is not there any more."""
    out = [aim(p)]
    while len(out) < 64:
        at, step = out[-1][:3], None
        for x in out[-1][3:].split('\\'):
            at = os.path.join(at, x)
            if not os.path.lexists(long(at)):
                break
            if kind(at)[0] == 'link':
                step = at
                break
        if step is None:
            return out + [short(os.path.realpath(long(p)))]
        out.append(os.path.normpath(os.path.join(aim(step), out[-1][len(step) + 1:])))
    raise Stop('a chain of links without an end: ' + short(p))


def still(folder):
    """Right before anything in a folder goes: the folder is still the one of this path, no part of it was turned into a link since."""
    need(same(os.path.realpath(long(folder))) == same(folder), 'the folder leads to another place now: ' + short(folder))


def written(p):
    """The path itself, before anything below it is looked at."""
    need(os.path.isabs(p) and p[1:3] == ':\\' and '/' not in p and not set(p[2:]) & set('*?<>|":'), 'not a plain absolute path: ' + p)
    need(os.path.normpath(p) == p and not any(x in ('', '.', '..') or x != x.rstrip(' .') for x in p.split('\\')[1:]), 'not in its normal form: ' + p)
    need(os.path.lexists(long(p)), 'not there: ' + p)
    q = p
    while len(q) > 3:
        need(kind(q)[0] != 'link', 'a link in the path: ' + q)
        q = os.path.dirname(q)
    need(same(os.path.realpath(p)) == same(p), 'resolves to another place: ' + p)


def look(p):
    """Everything below an entry, no link followed: files, folders, links, bytes. A link that leads out of BASE stops."""
    files = folders = links = size = 0
    names = {}
    todo = [long(p)] if kind(p)[0] == 'dir' else []
    if not todo:
        s = kind(p)[1]
        if s.st_nlink > 1:
            names[(s.st_dev, s.st_ino)] = [s.st_nlink, 1, p]
        return 1, 0, 0, s.st_size, names
    while todo:
        with os.scandir(todo.pop()) as it:
            for e in it:
                k, s = kind(e.path)
                if k == 'link':
                    for t in leads(e.path):
                        need(inside(t, BASE), 'a link that leads out: %s -> %s' % (short(e.path), t))
                    links += 1
                elif k == 'dir':
                    folders += 1
                    todo.append(e.path)
                else:
                    files += 1
                    size += s.st_size
                    if s.st_nlink > 1:
                        x = names.setdefault((s.st_dev, s.st_ino), [s.st_nlink, 0, short(e.path)])
                        x[1] += 1
    return files, folders, links, size, names


def rest():
    """The files of BASE that are not in the list, as one digest of path, size and time: this must not change."""
    out, listed, todo = [], {same(x[0]) for x in ENTRIES}, [long(BASE)]
    while todo:
        with os.scandir(todo.pop()) as it:
            for e in it:
                if same(e.path) in listed:
                    continue
                k, s = kind(e.path)
                if k == 'dir':
                    todo.append(e.path)
                out.append('%s\t%s\t%s\t%s' % (short(e.path), k, s.st_size if k == 'file' else '-', s.st_mtime_ns if k == 'file' else '-'))
    return len(out), sha256('\n'.join(sorted(out)).encode('utf-8', 'surrogatepass')).hexdigest()


def kept():
    """What was copied to D:, read once more and compared."""
    m = Path(KEPT) / 'MANIFEST.tsv'
    b = m.read_bytes()
    need(sha256(b).hexdigest() == KEPT_SHA, 'the manifest of the copies on D: is another one')
    n = 0
    for x in b.decode('utf-8').splitlines()[1:]:
        h, _, _, p, _, equal = x.split('\t')
        with open(long(str(Path(KEPT) / p)), 'rb') as f:
            need(equal == 'yes' and sha256(f.read()).hexdigest() == h, 'a copy on D: is not what the manifest says: ' + p)
        n += 1
    return n


def check():
    need(same(os.path.realpath(BASE)) == same(BASE), 'BASE resolves to another place')
    written(BASE)
    seen = [same(x[0]) for x in ENTRIES]
    need(len(set(seen)) == len(seen) and ENTRIES, 'a path stands twice, or none')
    for p, *_ in ENTRIES:
        need(inside(p, BASE), 'not inside BASE: ' + p)
        written(p)
        need(not any(inside(p, q[0]) for q in ENTRIES), 'inside another entry: ' + p)
    n, total, names = kept(), [0, 0, 0, 0], {}
    for p, *want in ENTRIES:
        *got, more = look(p)
        need(got == want, 'changed since the list was written: %s, counted %s, now %s' % (p, want, got))
        total = [a + b for a, b in zip(total, got)]
        for k, (links, here, path) in more.items():
            names.setdefault(k, [links, 0, path])[1] += here
    out = [x for x in names.values() if x[0] != x[1]]
    need(not out, 'a file has a second name outside of the list, %d of them: %s' % (len(out), out[0][2] if out else ''))
    return dict(entries=len(ENTRIES), files=total[0], folders=total[1] + sum(kind(x[0])[0] == 'dir' for x in ENTRIES), links=total[2], bytes=total[3], copies_on_D=n, second_names=len(names)), {k: x[0] for k, x in names.items()}


def state():
    n, h = rest()
    return dict(at=time.strftime('%Y-%m-%d %H:%M:%S'), entries_there=sum(os.path.lexists(long(x[0])) for x in ENTRIES), not_in_the_list=n, digest_of_these=h, free_on_the_drive=shutil.disk_usage(BASE).free)


def remove(p, log, names):
    """One entry, from the bottom up. Each thing is looked at once more right before it goes. names: how many names a file with several still has."""
    k, s = kind(p)
    still(os.path.dirname(p))
    if k == 'link':
        for t in leads(p):
            need(inside(t, BASE), 'a link that leads out: %s -> %s' % (short(p), t))
    if k == 'dir':
        with os.scandir(long(p)) as it:
            below = [e.path for e in it]
        for q in below:
            remove(q, log, names)
        still(p)
    if k == 'file':
        key = (s.st_dev, s.st_ino)
        need(s.st_nlink == names.get(key, 1), 'a file got another name since it was looked at: ' + short(p))
    try:
        if k != 'link' and s.st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
            os.chmod(long(p), stat.S_IWRITE)
        (os.rmdir if s.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY else os.unlink)(long(p))      # of a link the link itself, not what it leads to
        log[{'dir': 'folders', 'file': 'files', 'link': 'links'}[k]] += 1
        if k == 'file' and key in names:
            names[key] -= 1
    except OSError as e:                                 # in use, or its folder is not empty because of that: it stays and is named
        log['left'].append('%s: %s' % (short(p), type(e).__name__))


def main(argv):
    try:
        need(argv in (['check'],) or len(argv) == 3 and argv[0] == 'delete', 'usage')
        if argv[0] == 'delete':
            me = sha256(Path(__file__).read_bytes()).hexdigest()
            need(argv[1] == me, 'this file is not the one that was approved: it is ' + me)
            words = Path(argv[2]).read_text('utf-8').strip()
            need(words, 'no words of the owner')
            need(not os.path.lexists(RECEIPT), 'it has been run before: ' + RECEIPT)
        found, names = check()
        before = state()
    except (Stop, OSError, ValueError) as e:
        print('STOPPED, nothing removed:', e)
        return 1
    print('looked at', json.dumps(found))
    print('before', json.dumps(before))
    if argv[0] == 'check':
        print('check only, nothing removed')
        return 0
    log = dict(files=0, folders=0, links=0, left=[], stopped=None)
    with open(RECEIPT, 'x', encoding='utf-8', newline='\n') as f:
        def note(**x):
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
            f.flush()
            os.fsync(f.fileno())
        note(script=argv[1], owner=words, looked_at=found, before=before)
        try:
            for p, *_ in ENTRIES:
                written(p)
                remove(p, log, names)
                note(entry=p, gone=not os.path.lexists(long(p)))
        except (Stop, OSError) as e:
            log['stopped'] = str(e)
        after = state()
        well = not log['stopped'] and not log['left'] and after['entries_there'] == 0 and all(log[k] == found[k] for k in ('files', 'folders', 'links')) \
            and (after['not_in_the_list'], after['digest_of_these']) == (before['not_in_the_list'], before['digest_of_these'])
        note(removed=log, after=after, well=well)
    print('after', json.dumps(after))
    print('removed', json.dumps(dict(log, left=len(log['left']))), 'all well' if well else 'NOT ALL WELL, see the receipt')
    return 0 if well else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
