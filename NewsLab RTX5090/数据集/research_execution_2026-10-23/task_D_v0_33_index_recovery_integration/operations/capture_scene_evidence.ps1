$ErrorActionPreference='Stop'
$outputRoot=Join-Path (Split-Path -Parent $PSScriptRoot) 'readonly_evidence'
if(Test-Path -LiteralPath $outputRoot){throw 'Evidence destination exists; refusing overwrite/retry'}
New-Item -ItemType Directory -Path $outputRoot | Out-Null
$probePath=Join-Path $PSScriptRoot 'scene_hash_stream.py'
$psi=[System.Diagnostics.ProcessStartInfo]::new()
$psi.FileName='ssh'
$psi.UseShellExecute=$false
$psi.RedirectStandardInput=$true
$psi.RedirectStandardOutput=$true
$psi.RedirectStandardError=$true
$psi.CreateNoWindow=$true
$argsList=@('-i','C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','env','CUDA_VISIBLE_DEVICES=','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1','PYTHONDONTWRITEBYTECODE=1','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-')
foreach($arg in $argsList){$psi.ArgumentList.Add($arg)}
$started=(Get-Date).ToString('o')
$process=[System.Diagnostics.Process]::new();$process.StartInfo=$psi
if(-not $process.Start()){throw 'SSH start failed'}
$stderrTask=$process.StandardError.ReadToEndAsync()
$process.StandardInput.Write([System.IO.File]::ReadAllText($probePath))
$process.StandardInput.Close()
$utf8=[System.Text.UTF8Encoding]::new($false)
$sceneCount=0;$chunkWriter=$null;$chunkNumber=-1;$final=$null
$metaWriter=[System.IO.StreamWriter]::new((Join-Path $outputRoot 'metadata.jsonl'),$false,$utf8)
try {
  while($null -ne ($line=$process.StandardOutput.ReadLine())){
    $parsed=$line | ConvertFrom-Json
    if($parsed.kind -eq 'scene'){
      $wanted=[int][math]::Floor($sceneCount/256)
      if($wanted -ne $chunkNumber){
        if($null -ne $chunkWriter){$chunkWriter.Dispose()}
        $chunkNumber=$wanted
        $chunkWriter=[System.IO.StreamWriter]::new((Join-Path $outputRoot ('scenes-{0:D3}.jsonl' -f $chunkNumber)),$false,$utf8)
      }
      $chunkWriter.WriteLine($line);$sceneCount++
    } else {
      $metaWriter.WriteLine($line);$metaWriter.Flush()
      if($parsed.kind -eq 'final'){$final=$parsed}
      if($parsed.kind -eq 'header' -or $parsed.kind -eq 'key_order' -or $parsed.kind -eq 'final'){
        Write-Output ($parsed | Select-Object kind,status,anchors,recordings,count,scene_count,scene_hash_mismatches | ConvertTo-Json -Compress)
      }
    }
  }
} finally {
  if($null -ne $chunkWriter){$chunkWriter.Dispose()}
  $metaWriter.Dispose()
}
$process.WaitForExit()
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'ssh.stderr.txt'),$stderrTask.GetAwaiter().GetResult(),$utf8)
$receipt=[ordered]@{local_start=$started;local_end=(Get-Date).ToString('o');ssh_exit_code=$process.ExitCode;captured_scenes=$sceneCount;chunk_count=($chunkNumber+1);final=$final;probe_sha256=(Get-FileHash -LiteralPath $probePath -Algorithm SHA256).Hash.ToLower();continuous_monitor=$false}
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'CAPTURE_RECEIPT.json'),($receipt | ConvertTo-Json -Depth 8),$utf8)
Write-Output ($receipt | ConvertTo-Json -Depth 8 -Compress)
if($process.ExitCode -ne 0 -or $null -eq $final -or $final.status -ne 'PASS' -or $sceneCount -ne 3532){throw 'Evidence capture did not pass; no automatic retry'}
