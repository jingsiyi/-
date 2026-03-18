Set WshShell = CreateObject("WScript.Shell")
' 这里的 0 表示隐藏窗口运行
WshShell.Run "pythonw.exe F:\aproject\main.py", 0, False