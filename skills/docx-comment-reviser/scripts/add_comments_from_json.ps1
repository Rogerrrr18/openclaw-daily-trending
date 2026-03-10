param(
  [Parameter(Mandatory=$true)][string]$SourcePath,
  [Parameter(Mandatory=$true)][string]$OutputPath,
  [Parameter(Mandatory=$true)][string]$CommentsJsonPath
)

$ErrorActionPreference = 'Stop'

if (!(Test-Path -LiteralPath $SourcePath)) { throw "Source not found: $SourcePath" }
if (!(Test-Path -LiteralPath $CommentsJsonPath)) { throw "Comments json not found: $CommentsJsonPath" }

$items = Get-Content -LiteralPath $CommentsJsonPath -Raw -Encoding UTF8 | ConvertFrom-Json
if ($items.Count -eq 0) { throw "No comment items in JSON." }

$sourceDir = Split-Path -Parent $SourcePath
$sourceBase = [System.IO.Path]::GetFileNameWithoutExtension($SourcePath)
$backupPath = Join-Path $sourceDir ("{0}-backup-{1}.docx" -f $sourceBase, (Get-Date -Format 'yyyyMMdd-HHmmss'))
Copy-Item -LiteralPath $SourcePath -Destination $backupPath -Force

$tempWork = Join-Path $env:TEMP ("docx-comment-{0}.docx" -f ([guid]::NewGuid().ToString('N')))
Copy-Item -LiteralPath $SourcePath -Destination $tempWork -Force

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
  $doc = $word.Documents.Open($tempWork)

  foreach ($item in $items) {
    $heading = [string]$item.heading
    $commentText = [string]$item.comment
    if ([string]::IsNullOrWhiteSpace($heading)) { continue }

    $rng = $doc.Content
    $find = $rng.Find
    $find.Text = $heading
    $find.Forward = $true
    $find.Wrap = 1 # wdFindContinue

    if ($find.Execute()) {
      $doc.Comments.Add($rng, $commentText) | Out-Null
    }
  }

  $outDir = Split-Path -Parent $OutputPath
  if (!(Test-Path -LiteralPath $outDir)) {
    New-Item -ItemType Directory -Path $outDir -Force | Out-Null
  }

  $doc.Save()
  $doc.Close()
  Copy-Item -LiteralPath $tempWork -Destination $OutputPath -Force
}
finally {
  if ($word -ne $null) {
    $word.Quit()
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
  }
  if (Test-Path -LiteralPath $tempWork) { Remove-Item -LiteralPath $tempWork -Force }
}

Write-Output "BACKUP=$backupPath"
Write-Output "OUTPUT=$OutputPath"
