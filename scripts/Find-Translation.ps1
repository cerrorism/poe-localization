#Requires -Version 7.0
param([Parameter(Mandatory,Position=0)][string]$Path, [Parameter(Position=1)][int]$Id)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
Import-Module "$PSScriptRoot/lib/StringTable.psm1"

function Limit-Text([string]$Text, $Width) {
    if ($Text.Length -gt $Width) { return $Text.Substring(0,$Width-1) + '…' }
    $Text
}
$name = Resolve-TableName $Path
$table = Get-SourceTable $name
$sources = foreach ($pair in $table.Sources.GetEnumerator()) { "$($pair.Key) ($($pair.Value))" }
"Sources: $($sources -join ', ')  |  Total merged: $($table.English.Count) entries"
if (!$table.Chinese.Count) { 'WARNING: No SC entries found' }
"`nFile: $name"
$format = '{0,-4}  {1,-55}  {2,-40}'
'-' * 103
$format -f 'ID','EN','SC'
'-' * 103
$ids = [int[]]$table.English.Keys
[Array]::Sort($ids)
if ($PSBoundParameters.ContainsKey('Id')) {
    if (!$table.English.ContainsKey([string]$Id)) { "Entry ID $Id not found."; return }
    $ids = @($Id)
}
foreach ($key in $ids) {
    $en = $table.English[[string]$key].DefaultText
    $sc = $table.Chinese[[string]$key]
    $zh = $sc ? $sc.DefaultText : '(missing)'
    $format -f $key,(Limit-Text $en 55),(Limit-Text $zh 40)
}
'-' * 103
"Total: $($ids.Count) entries shown"
