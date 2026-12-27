[ "$(hostname)" = arm-a100 ] || { echo WRONG HOST; exit 2; }
one() {
  n=$1; p=$2; want="$3 $4"
  m=$(findmnt -no SOURCE,FSTYPE /home/thsxw/labdrive_home | tr -s ' ')
  [ "$m" = "thsxw@140.112.28.100:/home fuse.sshfs" ] || { echo "ROW $n STOP mount $m"; exit 2; }
  [ -d "$p" ] && [ ! -L "$p" ] && [ "$(realpath "$p")" = "$p" ] || { echo "ROW $n STOP path"; exit 2; }
  got=$(find "$p" -type f -printf '%s\n' | awk '{s+=$1;n++} END{printf "%d %.0f",n,s}')
  [ "$got" = "$want" ] || { echo "ROW $n STOP count $got listed $want"; exit 2; }
  rm -r -- "$p"; rc=$?
  [ "$rc" = 0 ] && [ ! -e "$p" ] || { echo "ROW $n STOP rc=$rc"; exit 2; }
  echo "ROW $n DELETED rc=$rc files,bytes=$got $(date '+%F %T') $p"
}
one 1 /home/thsxw/labdrive_home/CL1331_WF_formal01_2b4d513a7ea7f0ddf28df0d5d8b7ecc6b742163aa12293efb9abcd0c805cc0a0 7284 7620784274
one 2 /home/thsxw/labdrive_home/CL1331_WF_formal01_f7a6daf1b3874a0cf4aefc3955b36cd8d270a70c948d6dbfab68fbb2ef1a66d6 35956 37681532736
one 3 /home/thsxw/labdrive_home/CL1331_WF_formal01_f03c8062d5d0b12bf16eed9bb098cf0126fc603de97ea519f462223159120854 35956 37681532185
one 4 /home/thsxw/labdrive_home/CL1331_WF_formal01_01c3f5d59559b86a5259a04e940d6528bb2e537b34551a0dc65ad3070840f13d 35956 37681533802
one 5 /home/thsxw/labdrive_home/CL1331_WF_walk01_3e63f66be78d7310b529589c006313868694c6bb1b7607074730e3ec358fe595 172 163131670
one 6 /home/thsxw/labdrive_home/CL1331_WF_walk01_e1b0190da232c68c8279037d4f6ab1ddfd8bd3f1130137283becdbb918280287 78 75514419
one 7 /home/thsxw/labdrive_home/CL1331_WF_walk01_c413145f3c004390ec65861e4c2b4aec2b7980cbe3139bea0c7e6604d2a1f975 172 163131670
one 8 /home/thsxw/labdrive_home/CL1331_WF_walk01_436681ad6c857655d22e51cca34cfab522c481fcebe4a8327f0eba657a88c80b 54 50348055
one 9 /home/thsxw/labdrive_home/CL1331_WF_walk01_ddfc0825a2a519ffd9f98a4b53e12dc261c8346ba066cdb8fceb7e20cfbc58bf 172 163131670
one 10 /home/thsxw/labdrive_home/CL1331_WF_walk02_3509f86598d26926e32bfbe46af09be8c7ccdf8b6f0623ed37d2d252d743c3b5 172 163131670
one 11 /home/thsxw/labdrive_home/CL1331_WF_walk02_b54788ec943ae1c87258d3a199c0a6a3fc3dd4a983b9bd6e0d4b2ea6ff2e589c 1100 1130172996
one 12 /home/thsxw/labdrive_home/CL1331_WF_walk02_634119f7dc0214b0096027d577e11275bac0ec377e58d590282be3a892b3a169 1100 1130172823
one 13 /home/thsxw/labdrive_home/CL1331_WF_walk02_8e6f3485ac7bc582e064b4278d26fdf1122387b787e4633ef2c8bbd59b82bc74 1100 1130173132
one 14 /home/thsxw/labdrive_home/CL1331_WF_walk03_60ba798528e72c579d2cf1a3f2d052ca86ec6430327cc4a167fda3b79d1c6c9b 172 163131670
one 15 /home/thsxw/labdrive_home/CL1331_WF_walk01_setup 2 163140907
one 16 /home/thsxw/labdrive_home/CL1331_WF_walk02_setup 2 163140907
one 17 /home/thsxw/labdrive_home/CL1331_WF_walk03_setup 2 163140907
one 18 /home/thsxw/labdrive_home/CL1331_WF_neg-intact_4e234214c94dea79fff576a7d63e58b3ed5053b7a628486ce041129189bdaa00 24 4990805
one 19 /home/thsxw/labdrive_home/CL1331_WF_neg-intact_73e662f3fccaf98dfce474f90caa947291c2f82804bdb0bee473475688827354 24 4990805
one 20 /home/thsxw/labdrive_home/CL1331_WF_neg-intact_86cf16c789f39ce17b1107555a938e8792232a0d5e4774e20ed49dee574b20c8 24 4990805
one 21 /home/thsxw/labdrive_home/CL1331_WF_neg-flip_4faa66abd09a2cb5fe352f17d26061b0770812fa423d8c9c12a2ca247439a2a9 14 4990372
one 22 /home/thsxw/labdrive_home/CL1331_WF_neg-flip_72409cf51e34c88f18702a01186ae1ff1ea7ea0b5cd3cbe4c52433486a5410a2 18 4990526
one 23 /home/thsxw/labdrive_home/CL1331_WF_neg-flip_98b39240e0633bb34cce19abd77a8442f64a106b3a0019583bcd5b52ae6635bf 14 4990372
one 24 /home/thsxw/labdrive_home/CL1331_WF_neg-missing_1576d4587ad50649e733025153fdb572aeafafb73d9e359c71e75f0bb0f35608 16 4990433
one 25 /home/thsxw/labdrive_home/CL1331_WF_neg-missing_b8f4cc7d9da35a7dfbf1cc43fb9e368af139bad262edf9330467887d9222d394 12 4195805
one 26 /home/thsxw/labdrive_home/CL1331_WF_neg-missing_f7119f692fb75939652223a88d5d5c7937598bd2b8447538a5822ed0c6422e76 12 4195805
one 27 /home/thsxw/labdrive_home/CL1331_WF_bench01 426 364909755
echo ALL ROWS DONE
