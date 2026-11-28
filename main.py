import os
from datetime import datetime

save_name = 'DNR'
path = f'C:/Users/{os.getlogin()}/AppData/Local/FactoryGame/Saved/SaveGames'
folder_path = ''
file_path = ''

os.chdir(path)
for root, dirs, files in os.walk(path):
    for dir in dirs:
        for save in os.listdir(os.path.join(root, dir)):
            if save.find(save_name) >= 0:
                folder_path=os.path.join(root, dir).replace('\\', '/')

for root, dirs, files in os.walk(folder_path):
    file_time = 0.0
    for file in files:
        if file_path == '':
            file_path = os.path.join(root, file)
            file_time = datetime.fromtimestamp(os.path.getmtime(os.path.join(root, file)))
        if file_time < datetime.fromtimestamp(os.path.getmtime(os.path.join(root, file))) and file.find('.sav') >= 0:
            file_time = datetime.fromtimestamp(os.path.getmtime(os.path.join(root, file)))
            file_path = os.path.join(root, file)

print(file_path)