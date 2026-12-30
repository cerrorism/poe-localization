#Requires -Version 7.0
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

function Read-Paths($Name) {
    foreach ($line in [IO.File]::ReadLines("$PSScriptRoot/../docs/second_pass/$Name.txt")) {
        $path = $line.Trim().Replace('\','/') -creplace '^data_expansion4/localized/ez/text/', ''
        if ($path) { $path }
    }
}

function Format-Progress($Area, $Count, $Total) {
    '{0,-42} {1,4}/{2,4} {3,5:F1}%' -f $Area,$Count,$Total,(100*$Count/$Total)
}

foreach ($prefix in 'claude_review','second_pass_review') {
    $files = [ordered]@{}
    foreach ($path in Read-Paths "$($prefix)_files") { $files[$path] = $false }
    $duplicates = $unmatched = $done = 0
    foreach ($path in Read-Paths "$($prefix)_done") {
        if (!$files.Contains($path)) { $unmatched++ }
        elseif ($files[$path]) { $duplicates++ }
        else { $files[$path] = $true; $done++ }
    }
    $areas = [ordered]@{}
    $next = $null
    foreach ($path in $files.Keys) {
        $area = $path.Split('/')[1]
        if (!$areas.Contains($area)) { $areas[$area] = @{ Done=0; Total=0 } }
        $areas[$area].Total++
        if ($files[$path]) { $areas[$area].Done++ } else { $next ??= $path }
    }
    "`n$prefix (unique files)"
    foreach ($area in $areas.Keys) { Format-Progress $area $areas[$area].Done $areas[$area].Total }
    if ($files.Count) { Format-Progress TOTAL $done $files.Count } else { 'Empty master list' }
    "Duplicate in-scope records: $duplicates"
    "Unmatched records: $unmatched"
    "Next: $($next ?? 'complete')"
}
