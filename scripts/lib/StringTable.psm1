#Requires -Version 7.0
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = Split-Path (Split-Path $PSScriptRoot)
$packages = 'data','data_expansion1','data_expansion2','data_expansion4'
$overrides = Get-Content "$PSScriptRoot/../game_overrides.json" -Raw | ConvertFrom-Json -AsHashtable

function Get-TableNames {
    $seen = [Collections.Generic.HashSet[string]]::new()
    foreach ($package in $packages) {
        $base = "$root/$package/localized/en/text"
        if (![IO.Directory]::Exists($base)) { continue }
        foreach ($file in [IO.Directory]::GetFiles($base,'*.stringtable','AllDirectories') | Sort-Object) {
            $name = [IO.Path]::GetRelativePath($base,$file).Replace('\','/') -replace '\.stringtable$',''
            if ($seen.Add($name)) { $name }
        }
    }
}

function Resolve-TableName([string]$Path) {
    $name = $Path.Replace('\','/') -replace '\.stringtable$',''
    if ($name -match '(^|/)(\.{0,2})(/|$)|:') { throw "Invalid table path: $Path" }
    $name
}

function Read-StringTable($Path) {
    $xml = [xml]::new()
    $xml.PreserveWhitespace = $true
    $reader = [Xml.XmlReader]::Create([IO.Path]::GetFullPath($Path))
    try { $xml.Load($reader) } finally { $reader.Dispose() }
    $entries = [Collections.Specialized.OrderedDictionary]::new()
    foreach ($node in $xml.GetElementsByTagName('Entry')) {
        $id = [int]$node.ID
        $entry = [ordered]@{ ID=$id; Language=$null; DefaultText=''; FemaleText=''; GenderNeutralText='' }
        # Some source entries repeat FemaleText. The first element is authoritative.
        foreach ($field in 'Language','DefaultText','FemaleText','GenderNeutralText') {
            $child = $node.get_Item($field)
            if ($null -ne $child) { $entry[$field] = $child.InnerText }
        }
        # OrderedDictionary treats integer indices as positions.
        $entries[[string]$id] = $entry
    }
    return $entries
}

function Get-SourceTable($Name) {
    $en = @{}
    $sources = [ordered]@{}
    foreach ($package in $packages) {
        $file = "$root/$package/localized/en/text/$Name.stringtable"
        if (![IO.File]::Exists($file)) { continue }
        $entries = Read-StringTable $file
        if ($entries.Count) { $sources[$package] = $entries.Count }
        foreach ($key in $entries.Keys) { $en[$key] = $entries[$key] }
    }
    if (!$en.Count) { throw "No EN entries found for $Name" }
    $file = "$root/data_expansion4/localized/sc/text/$Name.stringtable"
    $sc = if ([IO.File]::Exists($file)) { Read-StringTable $file } else { @{} }
    @{ English=$en; Chinese=$sc; Sources=$sources }
}

function Write-StringTable($Path, $Name, $Entries) {
    $settings = [Xml.XmlWriterSettings]::new()
    $settings.Indent = $true
    $settings.NewLineChars = "`n"
    $settings.NewLineHandling = 'Entitize'
    $settings.OmitXmlDeclaration = $true
    $buffer = [Text.StringBuilder]::new()
    $writer = [Xml.XmlWriter]::Create($buffer,$settings)
    try {
        $writer.WriteStartElement('StringTableFile')
        $writer.WriteAttributeString('xmlns','xsi',$null,'http://www.w3.org/2001/XMLSchema-instance')
        $writer.WriteAttributeString('xmlns','xsd',$null,'http://www.w3.org/2001/XMLSchema')
        $writer.WriteElementString('Name',$Name.Replace('/','\'))
        $writer.WriteElementString('EntryCount',[string]$Entries.Count)
        $writer.WriteStartElement('Entries')
        foreach ($entry in $Entries.Values | Sort-Object { $_.ID }) {
            $writer.WriteStartElement('Entry')
            if ($null -ne $entry.Language) { $writer.WriteElementString('Language',$entry.Language) }
            $writer.WriteElementString('ID',[string]$entry.ID)
            $writer.WriteStartElement('DefaultText')
            $writer.WriteString($entry.DefaultText)
            $writer.WriteFullEndElement()
            foreach ($field in 'FemaleText','GenderNeutralText') {
                if ($entry[$field]) { $writer.WriteElementString($field,$entry[$field]) }
                else { $writer.WriteStartElement($field); $writer.WriteEndElement() }
            }
            $writer.WriteEndElement()
        }
        $writer.WriteEndElement()
        $writer.WriteEndElement()
    } finally { $writer.Dispose() }
    [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($Path))
    $header = '<?xml version="1.0" encoding="utf-8"?>'
    $body = $buffer.ToString().Replace(' />','/>').Replace('&#xD;','&#13;')
    [IO.File]::WriteAllText($Path,"$header`n$body`n")
}

function New-EzTable($Name, $Target, [switch]$Force) {
    if (!$Force -and [IO.File]::Exists($Target)) { return @{ Status='Skipped'; Missing=0 } }
    $source = Get-SourceTable $Name
    $game = $Name.StartsWith('game/')
    if ($game -and $overrides.Contains($Name)) {
        foreach ($pair in $overrides[$Name].GetEnumerator()) {
            $source.Chinese[$pair.Key] = @{ DefaultText=$pair.Value; FemaleText='' }
        }
    }
    $missing = 0
    foreach ($key in $source.English.Keys) {
        $entry = $source.English[$key]
        $zh = $source.Chinese[$key] ?? @{ DefaultText=''; FemaleText='' }
        if (($entry.DefaultText -or $entry.FemaleText) -and !$zh.DefaultText -and !$zh.FemaleText) { $missing++ }
        $entry.Language = $null
        foreach ($field in 'DefaultText','FemaleText') {
            if ($field -eq 'FemaleText' -and !$entry[$field]) { continue }
            if (!$game) { $entry[$field] = "[EN] $($entry[$field])`n[ZH] $($zh[$field])" }
            elseif ($zh[$field]) { $entry[$field] = $zh[$field] }
        }
    }
    Write-StringTable $Target $Name $source.English
    @{ Status='Created'; Missing=$missing; Sources=$source.Sources.Keys }
}
Export-ModuleMember -Function Get-TableNames,Resolve-TableName,Read-StringTable,Get-SourceTable,Write-StringTable,New-EzTable
