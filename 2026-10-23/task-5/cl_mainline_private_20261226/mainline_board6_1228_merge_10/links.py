# -*- coding: utf-8 -*-
from pathlib import Path
from hashlib import sha256
t=Path(__file__).resolve().parents[2]
for p,h in [
 [
  "cl_mainline_board_dense_20261222\\codex_science_20261226\\seven.png",
  "4ce64662bed4251f6c80785ec961879964068c8f68680f4ccc2edc923f78ae5a"
 ],
 [
  "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\WOMD_budget_by_group.png",
  "8d3749cfbf353420eb7bab39a06a3248a3bcfd4dbafc97abdd19258d6decc56e"
 ],
 [
  "cl_mainline_private_20261226\\mainline_board6_1228_s23_09\\WOMD_budget_by_group.pdf",
  "159501dff8f028db681cd50bbc6acd2b388756ebcde1715a902adaa57a4b66de"
 ],
 [
  "cl_mainline_private_20261226\\debt_r8_review_1227_01\\records\\mtr.txt",
  "596399565c6ec01aae800ea762458a305de8f3c0f8ff7d8b4fe58c6f90a9729b"
 ],
 [
  "cl_mainline_coord_resume_20261226\\takeover\\AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ]
]:
    r=sha256((t/p).read_bytes()).hexdigest()
    print(p,'observed',r,'expected',h)
    assert r==h
print('Source assets OK')