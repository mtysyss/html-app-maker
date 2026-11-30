on open droppedItems
	repeat with anItem in droppedItems
		set filePath to POSIX path of anItem
		if filePath ends with ".html" or filePath ends with ".htm" then
			set icnsPath to POSIX path of (path to resource "webapp.icns")
			set pyScript to POSIX path of (path to resource "make_app.py")
			do shell script "/usr/bin/python3 " & quoted form of pyScript & " " & quoted form of filePath & " " & quoted form of icnsPath
		end if
	end repeat
end open

on run
	set chosenFile to choose file with prompt "appモード化するHTMLファイルを選択してください：" of type {"public.html"}
	open {chosenFile}
end run
