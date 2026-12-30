#Requires -Version 7.0
[CmdletBinding(DefaultParameterSetName='Next')]
param(
    [switch]$SecondPass,
    [Parameter(ParameterSetName='Done')][string]$Done,
    [Parameter(ParameterSetName='Batch')][string]$DoneBatch,
    [Parameter(ParameterSetName='Peek')][ValidateRange(0,2147483647)][int]$Peek,
    [Parameter(ParameterSetName='Current')][switch]$Current,
    [Parameter(ParameterSetName='Stats')][switch]$Stats,
    [Parameter(ParameterSetName='Migration')][switch]$MigrateFromMd
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$dir = "$PSScriptRoot/../docs/second_pass"
$prefix = $SecondPass ? 'second_pass_review' : 'claude_review'
$master = "$dir/$($prefix)_files.txt"
$record = "$dir/$($prefix)_done.txt"
$active = "$dir/claude_review_inprogress.txt"

function Read-List($Path) {
    if ([IO.File]::Exists($Path)) {
        foreach ($line in [IO.File]::ReadLines($Path)) {
            if ($line.Trim()) { $line.Trim() }
        }
    }
}

if ($MigrateFromMd) {
    if (!$SecondPass) { throw 'Specify -SecondPass for tracker migration.' }
    $files = [ordered]@{}
    $completed = [ordered]@{}
    $areaDone = $false
    foreach ($line in [IO.File]::ReadLines("$dir/review_progress.md")) {
        if ($line -match '^###\s+.+\(\d+\s+files\)') { $areaDone = $false }
        if ($line -match '^\s*-\s*\[x\]\s+complete\s*$') { $areaDone = $true }
        if ($line -match '^\s*-\s*\[([ x~])\]\s+(conversations/\S+\.stringtable)\b') {
            $files[$Matches[2]] = $true
            if ($areaDone -or $Matches[1] -eq 'x') { $completed[$Matches[2]] = $true }
        }
    }
    [IO.File]::WriteAllLines($master, [string[]]$files.Keys)
    [IO.File]::WriteAllLines($record, [string[]]$completed.Keys)
    "Migrated $($files.Count) files and $($completed.Count) reviewed files"
    return
}

$files = @(Read-List $master)
$seen = [Collections.Generic.HashSet[string]]::new([string[]]@(Read-List $record))
if ($SecondPass) {
    if ($Current -or $DoneBatch) { throw 'Current and batch are only available for Claude review.' }
    $files = @([Linq.Enumerable]::Distinct([string[]]$files))
    $scope = [Collections.Generic.HashSet[string]]::new([string[]]$files)
    foreach ($item in $seen) {
        if (!$scope.Contains($item)) { throw "Unknown reviewed file: $item" }
    }
    if ($Done -and !$scope.Contains($Done)) { throw "Not in second-pass review list: $Done" }
}
if ($Done -or $DoneBatch) {
    $items = if ($Done) { $Done } else { -split $DoneBatch }
    $added = @(foreach ($item in $items) {
        if ($seen.Add($item)) { $item }
    })
    if ($added.Count) { [IO.File]::AppendAllLines($record, [string[]]$added) }
    if ($DoneBatch) { "Marked done: $($added.Count) file(s)" }
    elseif (!$added.Count) { "Already marked done: $Done" }
    else { "Marked done: $Done" }
    return
}

$remaining = @($files.Where({ !$seen.Contains($_) }))
$total = $files.Count
$count = $total - $remaining.Count
if ($Stats) {
    "Total files: $total"
    "Reviewed: $count"
    "Remaining: $($remaining.Count)"
    return
}
if ($Current) {
    $item = Read-List $active
    if (!$item) { 'No file in progress. Run without -Current to start.'; return }
    $item
} elseif ($PSBoundParameters.ContainsKey('Peek')) {
    $remaining | Select-Object -First $Peek
} elseif (!$remaining.Count) {
    if ($SecondPass) { 'All second-pass files reviewed!' }
    else { [IO.File]::WriteAllText($active, ''); 'All files reviewed!' }
    return
} else {
    if (!$SecondPass) { [IO.File]::WriteAllLines($active, [string[]]@($remaining[0])) }
    $remaining[0]
}
"  ($count/$total reviewed, $($remaining.Count) remaining)"
