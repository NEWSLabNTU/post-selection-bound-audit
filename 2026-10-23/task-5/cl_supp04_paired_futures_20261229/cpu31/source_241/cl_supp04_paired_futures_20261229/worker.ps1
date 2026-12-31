$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Kernel.cs') -CompilerOptions '/optimize'
[Paired]::Serve()
