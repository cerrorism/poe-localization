#Requires -Version 7.0
param([switch]$List)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
Import-Module "$PSScriptRoot/lib/StringTable.psm1"

function Get-BlankCategory($Name, $English) {
    if ($Name -match 'do_not_translate') { return 'Do not translate' }
    if ($Name -match 'debug') { return 'Debug files' }
    if ($Name -match '_template_|(^|[/_])test([0-9]*$|[/_])') { return 'Tests and templates' }
    $text = ($English -creplace '^\[EN\] ','').Trim()
    if ($text -in '','""') { return 'Empty source' }
    if ($text -cmatch '^(Bank|Trigger Conv|Script|Random|Cascade|Debug) Node [0-9]+$') { return 'Engine nodes' }
    if ($text -match '\bDEBUG\b') { return 'Debug labels' }
    'Needs inspection'
}

$total = $created = $blank = 0
$counts = @{}
foreach ($name in Get-TableNames) {
    $total++
    $path = "$PSScriptRoot/../data_expansion4/localized/ez/text/$name.stringtable"
    if (![IO.File]::Exists($path)) { continue }
    $created++
    $found = $false
    foreach ($entry in (Read-StringTable $path).Values) {
        $parts = $entry.DefaultText -csplit '\n\[ZH\]',2
        if ($parts.Count -ne 2 -or $parts[1].Trim()) { continue }
        $found = $true
        $kind = Get-BlankCategory $name $parts[0]
        $counts[$kind]++
        if ($List -and $kind -eq 'Needs inspection') { "$name $($entry.ID) $($parts[0])" }
    }
    if ($found) { $blank++ }
}
"`nEZ output location:  data_expansion4/localized/ez/`n"
"Unique paths (EN):        $total"
"EZ files created:         $created"
"Files with blank ZH:      $blank"
'Generation:               {0:F1}%' -f (100*$created/[Math]::Max(1,$total))
if (!$created) { 'No EZ files yet. Run just build-all'; return }
"`nBlank DefaultText entries by category (use -List for candidates)"
foreach ($kind in $counts.Keys | Sort-Object) { '{0,-25} {1}' -f $kind,$counts[$kind] }
