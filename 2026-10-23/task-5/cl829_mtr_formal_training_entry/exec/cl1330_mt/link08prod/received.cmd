set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw/MT139-CL1311-07-a01.CL1330_08
test "$(pwd -P)" = /home/thsxw/MT139-CL1311-07-a01.CL1330_08
date -Is
test ! -e parent.exit
test ! -s parent.errors
test "$(sha256sum reserved/challenge|cut -c1-64)" = 4e80a72d49d57a5a80ead6a72a90b43372d6dd49762cfe000724c1be82b42fea
/usr/bin/python3 -IB auto139/entry.py 714a2425e37d03737f2f29d42a26be91d3f2186f76818fd97d4b5c36c1ac6cab receive c3ec43fe29f809c3111faf5278ee1886715a3488a4b43dae9b8fd8fb14255eae f68bcda9cf53bf3c0abe7c973baa7a25095f0aea0ef2dac335638e38ee39eaa5 8f221a2154e0ac291e7b90758a9bfdfc4e6ff26c96ddf93900e81d1d7fc426a7 27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d
