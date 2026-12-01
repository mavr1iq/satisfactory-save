@echo off
chcp 65001 > nul

set save=ЛИМОНИ
echo %save%
python main.py -s %save% -p