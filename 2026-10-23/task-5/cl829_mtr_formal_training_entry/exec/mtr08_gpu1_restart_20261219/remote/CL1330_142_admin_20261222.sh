nvidia-smi --query-gpu=index,uuid,pci.bus_id,name,mig.mode.current,memory.total,memory.used,memory.free,driver_version --format=csv
set -eu
date -Is
nvidia-smi -L
nvidia-smi -i 0 | awk '/MIG devices:/{show=1} /Processes:/{exit} show'
R=/tmp3/thsxw_mtr_formal
B=$R/mtr08_gpu1_20261219
K=$R/control/cl829-mtr-nuplan-s20261008-gpu1
W=$R/mtr0708_resume/package_r1/tools/auto_resume_142.py
S=$B/state_resume
sha256sum "$W" "$B/facts/FACTS_S08_A0002.json" "$K/MTR_NUPLAN_S20261008_A0002.json"
export R B K W S
perl - <<'END_READ'
use strict;
use warnings;
use JSON::PP;
use Digest::SHA qw(sha256_hex);
use POSIX qw(strftime);
my ($r,$b,$k,$w,$s)=@ENV{qw(R B K W S)};
my $nas='/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002';
my $id='cl829-mtr-nuplan-s20261008-a0002';
my $o="$r/runs/$id";
my $j="$k/runner-$id";
sub small {
 my ($p,$n)=@_;
 return '' if -l $p or ! -f $p;
 open my $fh,'<',$p or die "metadata open failed\n";
 my $size=-s $fh;
 if($n && $size>$n){seek($fh,-$n,2) or die "seek\n"}
 elsif(!$n && $size>8388608){die "metadata size\n"}
 local $/;return scalar(<$fh>) // '';
}
sub emit {
 my ($key,$x,@fields)=@_;
 my %out;
 for my $f (@fields){$out{$f}=$x->{$f} if defined $x->{$f} && !ref $x->{$f}}
 print $key,' ',encode_json(\%out),"\n";
}
sub record {
 my ($key,$path,@fields)=@_;
 my $a=small($path,0);
 if(!$a){print "$key absent\n";return {}}
 my $x=eval{decode_json($a)};die "unreadable record\n" unless ref($x) eq 'HASH';
 emit($key,$x,@fields);
 return $x
}
sub proc {
 my ($pid,$arg)=@_;
 return 0 unless defined $pid && $pid=~/^\d+$/ && -d "/proc/$pid" && (stat("/proc/$pid"))[4]==$<;
 my $cmd=small("/proc/$pid/cmdline",0);
 return index($cmd,$arg)>=0 ? 1:0
}
record('chain',"$b/state_chain/CHAIN_DONE.json",qw(attempt outcome t));
my @watch=grep{length}split /\n/,small("$s/watch.log",32768);
my $last=eval{decode_json($watch[-1])}; die "watch tail\n" unless ref $last eq 'HASH';
emit('watch',$last,qw(pid t event attempt last_epoch checkpoints step_log_age_s outcome reason));
print 'watch_bound_live=',proc($last->{pid},"$w\0--facts\0$b/facts/FACTS_S08_A0002.json\0--facts-sha256\0a41582c1b12d6ab5c00248e27165b0b0d780fa4166446c3b6bfb65adc84cbe23"),"\n";
record('watch_done',"$s/WATCH_DONE.json",qw(t seed attempt outcome reason));
print 'claims=',scalar(()=glob("$s/claim_a[0-9][0-9][0-9][0-9].json")),' resume_log=',(-f "$k/RESUME_RECORD.jsonl"?1:0),"\n";
my $train=record('training',"$j/training.json",qw(pid time));
print 'training_bound_live=',proc($train->{pid},"$k/MTR_NUPLAN_S20261008_A0002.json"),"\n";
record('terminal',"$j/terminal.json",qw(rc time));
my $run="$o/runs/6ed211df6bff4deaab0585426490e088";
record('end',"$run/run_end_record.json",qw(run_identity terminal_state completed_epochs target_epochs));
my $steps="$run/step_log_rank0.jsonl";
my @tail=grep{length}split /\n/,small($steps,65536);
for my $line(reverse @tail){
 my $step=eval{decode_json($line)};next unless ref($step) eq 'HASH';
 emit('progress',$step,qw(epoch batch_idx global_step));
 print strftime("step_mtime=%Y-%m-%dT%H:%M:%S%z\n",localtime((stat($steps))[9]));last
}
my ($total,$ok)=(0,0);
for my $line(split /\n/,small("$o/RUN_LINEAGE.jsonl",0)){
 my $x=eval{decode_json($line)};die "lineage metadata\n" unless ref($x) eq 'HASH';
 next unless $x->{kind} eq 'checkpoint_complete';
 my $p=$x->{checkpoint_path};
 die "checkpoint name\n" unless $p=~m{^\Q$o\E/checkpoints/(epoch=\d{3}-[a-zA-Z0-9_-]+\.ckpt)$};
 my $q="$nas/$1.replica";$total++;
 my $a=small("$p.tensor_digests.json",0);my $c=small("$q.tensor_digests.json",0);
 my $t=eval{decode_json($a)};
 my $match=($a && $a eq $c && ref($t) eq 'HASH' && $t->{checkpoint} eq $p && $t->{replica} eq $q && !-l $p && !-l $q && -f $p && -f $q && (-s $p)==(-s $q))?1:0;
 print 'epoch=',$x->{epoch},' step=',$x->{global_step},' recorded_sha=',$x->{checkpoint_sha256},' receipt_sha=',($a?sha256_hex($a):'absent'),' pair=',$match,"\n";
 $ok+=$match
}
print "completed=$total paired=$ok\n";
END_READ
date -Is
