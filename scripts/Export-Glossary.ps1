#Requires -Version 7.0
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
Import-Module "$PSScriptRoot/lib/StringTable.psm1"
$dir = "$PSScriptRoot/../docs/glossary"
[void][IO.Directory]::CreateDirectory($dir)
$tasks = [ordered]@{
    characters = 'characters'
    places = 'maps'
    factions = 'factions'
    mechanics = 'abilities','afflictions','itemmods'
}
foreach ($task in $tasks.GetEnumerator()) {
    $csv = "$dir/$($task.Key).csv"
    $seen = [Collections.Generic.HashSet[string]]::new()
    if ([IO.File]::Exists($csv)) {
        foreach ($row in Import-Csv -LiteralPath $csv) { [void]$seen.Add($row.english) }
    } else { Set-Content -LiteralPath $csv -Value 'english,chinese,notes' }
    $processed = [Collections.Generic.HashSet[string]]::new()
    $rows = @(foreach ($name in $task.Value) {
        $path = "$PSScriptRoot/../data_expansion4/localized/ez/text/game/$name.stringtable"
        if (![IO.File]::Exists($path)) { Write-Warning "Missing $path"; continue }
        foreach ($entry in (Read-StringTable $path).Values) {
            $en = $zh = ''
            foreach ($line in $entry.DefaultText.Split("`n")) {
                if ($line.Trim() -cmatch '^\[EN\] (.+)$') { $en = $Matches[1].Trim() }
                if ($line.Trim() -cmatch '^\[ZH\] (.+)$') { $zh = $Matches[1].Trim() }
            }
            if ($en -and $zh -and $processed.Add($en) -and $seen.Add($en)) {
                [pscustomobject]@{ english=$en; chinese=$zh; notes='' }
            }
        }
    })
    if ($rows.Count) { $rows | Export-Csv -LiteralPath $csv -Append -UseQuotes AsNeeded }
    "$($task.Key).csv: $($rows.Count) new rows added ($($processed.Count) total entries processed)"
}
