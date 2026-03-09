param(
  [Parameter(Mandatory=$true)]
  [string]$Folder,

  [string[]]$Files = @('5ni-sp.xlsx','JZ-im.xlsx'),

  [string]$OutputSuffix = '_from_excel.opju'
)

$ErrorActionPreference = 'Stop'

if (!(Test-Path -LiteralPath $Folder)) {
  throw "Folder not found: $Folder"
}

$origin = New-Object -ComObject Origin.ApplicationSI
$origin.Visible = 0

try {
  foreach ($f in $Files) {
    $xlsx = Join-Path $Folder $f
    if (!(Test-Path -LiteralPath $xlsx)) {
      Write-Warning "Skip missing file: $xlsx"
      continue
    }

    $base = [IO.Path]::GetFileNameWithoutExtension($f)
    $out = Join-Path $Folder ($base + $OutputSuffix)

    $origin.BeginSession() | Out-Null
    $origin.NewProject() | Out-Null

    $cmd = @"
impExcel fname:="$xlsx";
// Col(B)=X Temp, Col(C)=Y TG, Col(E)=X Temp.1, Col(F)=Y DTG
wks.col2.type=4;
wks.col3.type=1;
wks.col5.type=4;
wks.col6.type=1;

// TG: Temp vs TG
plotxy (2,3) plot:=200;
// DTG: Temp.1 vs DTG on right Y axis
plotxy (5,6) plot:=200 ogl:=1!;

label -xb Temperature (°C);
label -yl TG / DTG;
"@

    $origin.Execute($cmd) | Out-Null
    $ok = $origin.Save($out)
    Write-Output "Saved=$ok -> $out"

    $origin.EndSession() | Out-Null
  }
}
finally {
  $origin.Exit()
  [Runtime.InteropServices.Marshal]::ReleaseComObject($origin) | Out-Null
}
