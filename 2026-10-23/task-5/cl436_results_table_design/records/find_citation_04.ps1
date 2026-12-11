param(
    [Parameter(Mandatory)][ValidateSet("spec","amendment","seed","registration")][string]$Source,
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$Pattern
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$files = @{
    spec = "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
    amendment = "cl436_womd_reader_implementation/s12/stage/dev33/governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md"
    seed = "cl436_womd_reader_implementation/s12/stage/dev33/womdr/seed_main.py"
    registration = "cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md"
}
Select-String -LiteralPath (Join-Path $root $files[$Source]) -Pattern $Pattern -Encoding UTF8
