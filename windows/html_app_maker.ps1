param([string[]]$Files)

Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing

function New-CustomIco {
    param([string]$OutPath, [string]$Style = "tool")
    $bmp = New-Object System.Drawing.Bitmap(64, 64)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias

    $rect = New-Object System.Drawing.Rectangle(2, 2, 60, 60)
    if ($Style -eq "tool") {
        $c1 = [System.Drawing.Color]::FromArgb(255, 14, 165, 233)
        $c2 = [System.Drawing.Color]::FromArgb(255, 30, 58, 138)
    } else {
        $c1 = [System.Drawing.Color]::FromArgb(255, 139, 92, 246)
        $c2 = [System.Drawing.Color]::FromArgb(255, 16, 185, 129)
    }
    $brush = New-Object System.Drawing.Drawing2D.LinearGradientBrush($rect, $c1, $c2, 45.0)
    $g.FillEllipse($brush, 2, 2, 60, 60)

    $pen = New-Object System.Drawing.Pen([System.Drawing.Color]::White, 3.0)
    $g.DrawEllipse($pen, 3, 3, 58, 58)

    $winBrush = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(235, 255, 255, 255))
    $g.FillRectangle($winBrush, 15, 18, 34, 28)
    $barBrush = New-Object System.Drawing.SolidBrush($c2)
    $g.FillRectangle($barBrush, 15, 18, 34, 7)

    $font = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
    $txtBrush = New-Object System.Drawing.SolidBrush($c2)
    $g.DrawString("HTML", $font, $txtBrush, 16, 27)
    $g.Dispose()

    $msPng = New-Object System.IO.MemoryStream
    $bmp.Save($msPng, [System.Drawing.Imaging.ImageFormat]::Png)
    $pngBytes = $msPng.ToArray()
    $msPng.Dispose()
    $bmp.Dispose()

    $fs = [System.IO.File]::Open($OutPath, [System.IO.FileMode]::Create)
    $bw = New-Object System.IO.BinaryWriter($fs)
    $bw.Write([uint16]0)
    $bw.Write([uint16]1)
    $bw.Write([uint16]1)
    $bw.Write([byte]64)
    $bw.Write([byte]64)
    $bw.Write([byte]0)
    $bw.Write([byte]0)
    $bw.Write([uint16]1)
    $bw.Write([uint16]32)
    $bw.Write([uint32]$pngBytes.Length)
    $bw.Write([uint32]22)
    $bw.Write($pngBytes)
    $bw.Close()
    $fs.Close()
}

function Get-DefaultBrowserExe {
    try {
        $progId = (Get-ItemProperty "HKCU:\Software\Microsoft\Windows\Shell\Associations\UrlAssociations\https\UserChoice" -ErrorAction SilentlyContinue).ProgId
        if (-not $progId) {
            $progId = (Get-ItemProperty "HKCU:\Software\Microsoft\Windows\Shell\Associations\UrlAssociations\http\UserChoice" -ErrorAction SilentlyContinue).ProgId
        }
        if ($progId) {
            $cmd = (Get-ItemProperty "Registry::HKEY_CLASSES_ROOT\$progId\shell\open\command" -ErrorAction SilentlyContinue).'(Default)'
            if ($cmd -match '^"([^"]+)"') {
                return $Matches[1]
            } elseif ($cmd -match '^(\S+)') {
                return $Matches[1]
            }
        }
    } catch {}
    foreach ($fallback in @(
        "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "C:\Program Files\Google\Chrome\Application\chrome.exe"
    )) {
        if (Test-Path $fallback) { return $fallback }
    }
    return "msedge.exe"
}

$appDir = Join-Path $env:LOCALAPPDATA "HtmlAppMaker"
if (-not (Test-Path $appDir)) { New-Item -ItemType Directory -Path $appDir -Force | Out-Null }

$toolIco = Join-Path $appDir "tool_icon.ico"
$webIco  = Join-Path $appDir "webapp_icon.ico"
if (-not (Test-Path $toolIco)) { New-CustomIco -OutPath $toolIco -Style "tool" }
if (-not (Test-Path $webIco))  { New-CustomIco -OutPath $webIco  -Style "webapp" }

if ($Files -and $Files.Count -eq 1 -and $Files[0] -eq "__INIT_ONLY__") { exit }

if (-not $Files -or $Files.Count -eq 0) {
    $dlg = New-Object System.Windows.Forms.OpenFileDialog
    $dlg.Title = "HTMLファイルを選択"
    $dlg.Filter = "HTML Files (*.html;*.htm)|*.html;*.htm|All Files (*.*)|*.*"
    $dlg.Multiselect = $true
    if ($dlg.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) {
        $Files = $dlg.FileNames
    } else {
        exit
    }
}

$browserExe = Get-DefaultBrowserExe
$exeLower = $browserExe.ToLower()
$isChromium = ($exeLower -match "(chrome|msedge|brave|vivaldi|opera|chromium)\.exe$")

$desktop = [Environment]::GetFolderPath('Desktop')
$ws = New-Object -ComObject WScript.Shell

foreach ($f in $Files) {
    if (-not (Test-Path -LiteralPath $f)) { continue }
    $item = Get-Item -LiteralPath $f
    if ($item.Extension -notmatch '^\.(html|htm)$') { continue }
    $uri = ([System.Uri]$item.FullName).AbsoluteUri
    $lnkPath = Join-Path $desktop ($item.BaseName + '.lnk')

    $s = $ws.CreateShortcut($lnkPath)
    $s.TargetPath = $browserExe
    if ($isChromium) {
        $s.Arguments = '--app="' + $uri + '"'
    } else {
        $s.Arguments = '"' + $uri + '"'
    }
    $s.IconLocation = $webIco + ',0'
    $s.Save()

    Start-Process -FilePath $browserExe -ArgumentList $s.Arguments
}
