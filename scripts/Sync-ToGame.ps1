#Requires -Version 7.0
param([string]$GameRoot = $env:POE_GAME_DATA_DIR, [switch]$DryRun)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
if (!$GameRoot) { throw 'Specify -GameRoot or set POE_GAME_DATA_DIR.' }
$GameRoot = (Resolve-Path -LiteralPath $GameRoot).ProviderPath
if (![IO.File]::Exists("$GameRoot/data/localized/en/language.xml")) {
    throw "Expected PillarsOfEternity_Data with English localization: $GameRoot"
}
if ($DryRun) { 'DRY RUN — no files will be copied' }
$copied = $same = $bytes = 0
foreach ($package in 'data','data_expansion4') {
    $source = "$PSScriptRoot/../$package/localized/ez"
    foreach ($file in Get-ChildItem -LiteralPath $source -File -Recurse -Force) {
        $rel = [IO.Path]::GetRelativePath($source,$file.FullName)
        $dest = "$GameRoot/$package/localized/ez/$rel"
        if ([IO.File]::Exists($dest) -and
            (Get-FileHash -LiteralPath $dest).Hash -eq (Get-FileHash -LiteralPath $file.FullName).Hash) {
            $same++
            continue
        }
        if (!$DryRun) {
            [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dest))
            [IO.File]::Copy($file.FullName,$dest,$true)
        }
        $copied++
        $bytes += $file.Length
        "  [$($DryRun ? 'would copy' : 'copied')] $rel ($($file.Length) bytes)"
    }
}
"$($DryRun ? 'Would copy' : 'Copied'): $copied files ($bytes bytes)"
"Already up-to-date: $same files"
