@echo off
chcp 65001 >nul
setlocal EnableDelayedExpansion

if "%~1"=="" (
    echo [使い方] HTMLファイル(.html / .htm)をこのアイコンの上にドラッグ＆ドロップしてください。
    pause
    exit /b
)

:LOOP
if "%~1"=="" goto END
set "EXT=%~x1"
if /I "%EXT%"==".html" goto PROCESS
if /I "%EXT%"==".htm" goto PROCESS
shift
goto LOOP

:PROCESS
set "HTML_PATH=%~f1"
set "APP_NAME=%~n1"
set "URL_PATH=file:///%HTML_PATH:\=/%"
set "LNK_PATH=%USERPROFILE%\Desktop\%APP_NAME%.lnk"

powershell -NoProfile -Command ^
  "$ws = New-Object -ComObject WScript.Shell; " ^
  "$s = $ws.CreateShortcut('%LNK_PATH%'); " ^
  "$s.TargetPath = 'chrome.exe'; " ^
  "$s.Arguments = '--app=\"%URL_PATH%\"'; " ^
  "$s.IconLocation = 'chrome.exe,0'; " ^
  "$s.Save()"

start "" chrome.exe --app="%URL_PATH%"
shift
goto LOOP

:END
endlocal
