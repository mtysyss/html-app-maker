on run
	set chosenFiles to choose file with prompt "アプリ化するHTMLファイルを選択してください" of type {"public.html", "html", "htm"} with multiple selections allowed
	processFiles(chosenFiles)
end run

on open droppedItems
	processFiles(droppedItems)
end open

on processFiles(fileList)
	set resPath to POSIX path of (path to resource "make_app.py")
	set resDir to POSIX path of (path to resources folder)
	repeat with anItem in fileList
		set itemPath to POSIX path of anItem
		if itemPath ends with ".html" or itemPath ends with ".htm" or itemPath ends with ".HTML" or itemPath ends with ".HTM" then
			do shell script "/usr/bin/python3 " & quoted form of resPath & " " & quoted form of resDir & " " & quoted form of itemPath
		end if
	end repeat
end processFiles
