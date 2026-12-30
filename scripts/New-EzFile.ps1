#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory,Position=0,ParameterSetName='Single')][string]$Path,
    [Parameter(Mandatory,ParameterSetName='Batch')][switch]$All,
    [switch]$Force
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Import-Module "$PSScriptRoot/lib/StringTable.psm1"
$root = Split-Path $PSScriptRoot
$names = if ($All) { Get-TableNames } else { Resolve-TableName $Path }
foreach ($package in 'data','data_expansion4') {
    $dir = "$root/$package/localized/ez"
    if (![IO.File]::Exists("$dir/language.xml")) {
        [void][IO.Directory]::CreateDirectory($dir)
        @"
<?xml version="1.0" encoding="utf-8"?>
<Language>
  <Name>ez</Name>
  <GUIString>EZ (English-Chinese Bilingual)</GUIString>
</Language>
"@ | Set-Content -LiteralPath "$dir/language.xml"
    }
}
$created = $skipped = $missing = $errors = 0
foreach ($name in $names) {
    $target = "$root/data_expansion4/localized/ez/text/$name.stringtable"
    try {
        $result = New-EzTable $name $target -Force:$Force
        if ($result.Status -eq 'Skipped') {
            $skipped++
            if (!$All) { "Skipped (already exists): $target" }
            continue
        }
        $created++
        "Created: $name"
        if (!$All) { "Sources: $($result.Sources -join ', ')" }
        if ($result.Missing) { $missing++; "  $($result.Missing) missing SC" }
    } catch {
        if (!$All) { throw }
        $errors++
        Write-Warning "$name - $_"
    }
}
if ($All) {
    "Total unique paths: $($created+$skipped+$errors)"
    "Created: $created"
    "Skipped: $skipped"
    "Errors: $errors"
    "Need translation: $missing"
    if ($errors) { throw "$errors generation errors" }
}
