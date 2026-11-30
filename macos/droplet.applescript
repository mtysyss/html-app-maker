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
	set pyScript to resDir & "make_app.py"
	repeat with anItem in fileList
		set itemPath to POSIX path of anItem
		if itemPath ends with ".html" or itemPath ends with ".htm" or itemPath ends with ".HTML" or itemPath ends with ".HTM" then
			do shell script "/usr/bin/python3 " & quoted form of pyScript & " " & quoted form of resDir & " " & quoted form of itemPath
		end if
	end repeat
end processFiles
