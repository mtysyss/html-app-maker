on run
	set chosenFiles to choose file with prompt "Select HTML File" of type {"public.html", "html", "htm"} with multiple selections allowed
	my processFiles(chosenFiles)
end run

on open droppedItems
	my processFiles(droppedItems)
end open

on processFiles(fileList)
	set appBundle to POSIX path of (path to me)
	set resDir to appBundle & "Contents/Resources/"
	set desktopDir to POSIX path of (path to desktop folder)

	repeat with anItem in fileList
		set itemPath to POSIX path of anItem
		if itemPath ends with ".html" or itemPath ends with ".htm" or itemPath ends with ".HTML" or itemPath ends with ".HTM" then
			set fileName to do shell script "basename " & quoted form of itemPath
			set baseName to do shell script "f=" & quoted form of fileName & "; echo \"${f%.*}\""
			set fileURL to do shell script "osascript -l JavaScript -e \"function run(a){return file://+encodeURI(a[0])}\" " & quoted form of itemPath
			set outApp to desktopDir & baseName & ".app"

			set browserPath to my resolveBrowserApp()
			set tmpScpt to "/tmp/htmlapp_" & (random number from 10000 to 99999) & ".applescript"

			if browserPath is not "" then
				set scptBody to "do shell script \"open -na \" & quoted form of \"" & browserPath & "\" & \" --args --app=\" & quoted form of \"" & fileURL & "\""
			else
				set scptBody to "tell application \"Safari\"" & linefeed & "activate" & linefeed & "open location \"" & fileURL & "\"" & linefeed & "end tell" & linefeed & "delay 0.6" & linefeed & "tell application \"System Events\" to tell process \"Safari\"" & linefeed & "try" & linefeed & "click menu item \"ツールバーを隠す\" of menu \"表示\" of menu bar 1" & linefeed & "on error" & linefeed & "try" & linefeed & "click menu item \"Hide Toolbar\" of menu \"View\" of menu bar 1" & linefeed & "end try" & linefeed & "end try" & linefeed & "end tell"
			end if

			do shell script "rm -rf " & quoted form of outApp
			do shell script "printf %s " & quoted form of scptBody & " > " & quoted form of tmpScpt
			do shell script "osacompile -o " & quoted form of outApp & " " & quoted form of tmpScpt & " && rm -f " & quoted form of tmpScpt

			set outRes to outApp & "/Contents/Resources/"
			set outPlist to outApp & "/Contents/Info.plist"
			do shell script "rm -f " & quoted form of (outRes & "applet.icns") & " && cp -f " & quoted form of (resDir & "webapp.icns") & " " & quoted form of (outRes & "webapp.icns")
			do shell script "/usr/libexec/PlistBuddy -c \"Delete :CFBundleIconFile\" " & quoted form of outPlist & " 2>/dev/null || true; /usr/libexec/PlistBuddy -c \"Add :CFBundleIconFile string webapp\" " & quoted form of outPlist
			do shell script "xattr -cr " & quoted form of outApp & " 2>/dev/null || true"

			if browserPath is not "" then
				do shell script "open -na " & quoted form of browserPath & " --args --app=" & quoted form of fileURL
			else
				do shell script "open -a Safari " & quoted form of fileURL
			end if
		end if
	end repeat
end processFiles

on resolveBrowserApp()
	set jxa to "ObjC.import(AppKit);var ws=$.NSWorkspace.sharedWorkspace;var u=ws.URLForApplicationToOpenURL($.NSURL.URLWithString(https://example.com));var p=u?ObjC.unwrap(u.path):;var lp=p.toLowerCase();if(lp.indexOf(chrome)!==-1||lp.indexOf(edge)!==-1||lp.indexOf(brave)!==-1||lp.indexOf(vivaldi)!==-1||lp.indexOf(chromium)!==-1||lp.indexOf(arc)!==-1){p;}else{var ids=[com.google.Chrome,com.microsoft.edgemac,com.brave.Browser,com.vivaldi.Vivaldi,org.chromium.Chromium];var found=;for(var i=0;i<ids.length;i++){var au=ws.URLForApplicationWithBundleIdentifier(ids[i]);if(au&&!au.isNil()){found=ObjC.unwrap(au.path);break;}}found;}"
	return do shell script "osascript -l JavaScript -e " & quoted form of jxa
end resolveBrowserApp
