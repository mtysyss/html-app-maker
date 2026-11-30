@echo off
set "APP_DIR=%LOCALAPPDATA%\HTMLAppTool"
if not exist "%APP_DIR%" mkdir "%APP_DIR%"

copy /Y "%~dp0html_app_maker.ps1" "%APP_DIR%\html_app_maker.ps1" >nul

> "%APP_DIR%\launcher.vbs" (
    echo Set ws = CreateObject("WScript.Shell"^)
    echo ps = ws.ExpandEnvironmentStrings("%%LOCALAPPDATA%%\HTMLAppTool\html_app_maker.ps1"^)
    echo args = ""
    echo For Each a In WScript.Arguments
    echo     args = args ^& " """ ^& a ^& """"
    echo Next
    echo ws.Run "powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File """ ^& ps ^& """" ^& args, 0, False
)

powershell -NoProfile -ExecutionPolicy Bypass -Command "& '%APP_DIR%\html_app_maker.ps1' -Files @('__INIT_ONLY__'); $ws = New-Object -ComObject WScript.Shell; $desktop = [Environment]::GetFolderPath('Desktop'); $lnk = $ws.CreateShortcut((Join-Path $desktop 'HTMLAppTool.lnk')); $lnk.TargetPath = 'wscript.exe'; $lnk.Arguments = '\"' + (Join-Path $env:LOCALAPPDATA 'HTMLAppTool\launcher.vbs') + '\"'; $lnk.IconLocation = (Join-Path $env:LOCALAPPDATA 'HTMLAppTool\tool_icon.ico') + ',0'; $lnk.Save()"

echo Setup Complete: HTMLAppTool shortcut created on Desktop.
pause
