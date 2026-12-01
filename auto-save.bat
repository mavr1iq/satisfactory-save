@echo off
chcp 65001 > nul

cd /d "F:\Programming\projects\python\additional\satisfactory-save"

set save=ЛИМОНИ
echo %save%

start "" /b python main.py -s %save% -p
