#Requires -Version 7.0
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Import-Module "$PSScriptRoot/lib/StringTable.psm1"
$root = Split-Path $PSScriptRoot
$tmp = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
[void][IO.Directory]::CreateDirectory($tmp)

function Get-Tokens([string]$Text) {
    $tokens = [regex]::Matches($Text,'\{[^}]+\}|\[XB1_\w+\]|\[\w+ (?:Max|Min) Roll\]|\d+%')
    ($tokens | ForEach-Object Value | Sort-Object -CaseSensitive) -join '|'
}

function Assert-Entry($Expected,$Actual,$Context) {
    foreach ($field in 'ID','Language','DefaultText','FemaleText','GenderNeutralText') {
        if ($Expected[$field] -cne $Actual[$field]) { throw "$Context mismatch in $field" }
    }
}

try {
    $target = "$tmp/test.stringtable"
    $changes = Get-Content "$PSScriptRoot/game_overrides.json" -Raw | ConvertFrom-Json -AsHashtable
    $expected = @(2463) + @(2470..2791 | Where-Object { $_ -ne 2523 })
    if (Compare-Object $expected ([int[]]$changes['game/gui'].Keys)) { throw 'GUI override IDs changed' }
    foreach ($name in $changes.Keys) {
        $en = (Get-SourceTable $name).English
        $current = Read-StringTable "$root/data_expansion4/localized/ez/text/$name.stringtable"
        if (Compare-Object @($en.Keys) @($current.Keys)) { throw "$name ID mismatch" }
        $null = New-EzTable $name $target -Force
        $generated = Read-StringTable $target
        foreach ($key in $changes[$name].Keys) {
            $text = $changes[$name][$key]
            $english = $en[$key].DefaultText
            if ([bool]$english -ne [bool]$text -or (Get-Tokens $english) -cne (Get-Tokens $text)) {
                throw "$name $key placeholder mismatch"
            }
            if ($current[$key].DefaultText -cne $text -or $null -ne $generated[$key].Language) {
                throw "$name $key override mismatch"
            }
            Assert-Entry $current[$key] $generated[$key] "$name $key"
        }
    }
    $entries = Read-StringTable "$root/data/localized/en/text/game/gui.stringtable"
    if ($entries['2470'].Language -cne 'english') { throw 'Missing language metadata' }
    Write-StringTable $target 'game/gui' $entries
    $roundTrip = Read-StringTable $target
    if ($entries.Count -ne $roundTrip.Count) { throw 'Entry count changed' }
    foreach ($key in $entries.Keys) { Assert-Entry $entries[$key] $roundTrip[$key] "GUI $key" }

    $null = New-EzTable 'conversations/00_dyrwood/00_cv_aelys' $target -Force
    $xml = [IO.File]::ReadAllText($target)
    if ($xml.Contains('&#13;') -or !$xml.Contains("`n[ZH] ")) { throw 'Bilingual line breaks changed' }
    $ids = [int[]](Read-StringTable $target).Keys
    if (($ids -join ',') -ne (($ids | Sort-Object) -join ',')) { throw 'IDs out of order' }
    if ((New-EzTable 'game/gui' $target).Status -ne 'Skipped' -or [IO.File]::ReadAllText($target) -cne $xml) {
        throw 'Existing translations overwritten without -Force'
    }
    $null = New-EzTable 'conversations/px4/px4_cv_steward' $target -Force
    if (!(Read-StringTable $target)['2'].FemaleText.Contains('夫人，好消息。')) {
        throw 'First FemaleText lost to duplicate empty element'
    }
    'Build checks passed'
} finally {
    Remove-Item -LiteralPath $tmp -Recurse -Force
}
