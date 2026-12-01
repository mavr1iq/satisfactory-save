import argparse
import os
import shutil
import subprocess
from datetime import datetime
from time import sleep


def from_git_to_git_save(save_name):
    path = f'C:/Users/{os.getlogin()}/AppData/Local/FactoryGame/Saved/SaveGames'
    root_path = os.path.realpath(__file__).replace('\\main.py', '')
    folder_path = ''
    file_path = ''

    os.chdir(path)
    for root, dirs, files in os.walk(path):
        folder_time = 0.0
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
                    break
            if folder_path == '':
                folder_path = os.path.join(root, dir)
                folder_time = datetime.fromtimestamp(os.path.getmtime(os.path.join(root, dir)))
            elif file_path == '' and (datetime.fromtimestamp(folder_time) < datetime.fromtimestamp(os.path.getmtime(os.path.join(root, dir)))):
                folder_time = datetime.fromtimestamp(os.path.getmtime(os.path.join(root, dir)))
                folder_path = os.path.join(root, dir).replace('\\', '/')
            break


    subprocess.run(['git', 'pull'], cwd=f'{os.path.realpath(__file__)
                   .replace('\\main.py', '')
                   .replace('\\', '/')}')

    git_time = ((subprocess.run(['git', 'log', '-1', '--pretty="%ci"', '--', f'{save_name}.sav'], stdout=subprocess.PIPE, cwd=f'{root_path
                              .replace('\\', '/')}/.git')
                .stdout.decode('utf-8')
                .replace('\n', '')
                .replace('"', ''))
                .replace(' +0200', ''))

    if file_path == '' or (datetime.fromtimestamp(os.path.getmtime(file_path)) < datetime.strptime(git_time, '%Y-%m-%d %H:%M:%S')):
        # save from git is newer or doesn't exist locally
        print('pulling from git')
        err = subprocess.run(['git', 'checkout', 'main', '--', f'{save_name}.sav'], stderr=subprocess.PIPE, cwd=root_path).stderr
        if str(err) != "b''":
            print(str(err).split('pathspec')[-1].replace('\\n"', '').strip())
            exit()

        if file_path != '':
            print(file_path)
            shutil.move(f'{folder_path}/{save_name}.sav', f'{folder_path}/{save_name}_backup.sav')

        shutil.move(f'{root_path}\\{save_name}.sav', f'{folder_path}/{save_name}.sav')

    elif git_time == '' or (datetime.fromtimestamp(os.path.getmtime(file_path)) > datetime.strptime(git_time, '%Y-%m-%d %H:%M:%S')):
        # local save is newer or doesn't exist on git
        print('saving to git')
        shutil.copy(file_path, f'{root_path}')
        shutil.move(f'{root_path + '\\' + file_path.split('\\')[-1]}', f'{root_path + '\\' + save_name}.sav')
        subprocess.run(['git', 'add', f'{save_name}.sav'], cwd=root_path)
        subprocess.run(['git', 'commit', '-m', f'"{datetime.strftime(datetime.fromtimestamp(os.path.getmtime(file_path)), '%Y-%m-%d %H:%M:%S')} {save_name}.sav"'], cwd=root_path)
        subprocess.run(['git', 'push'], cwd=root_path)
        os.remove(f'{root_path + '\\' + save_name}.sav')


def process(save_name):
    output = ''
    while str(output) != "b''":
        from_git_to_git_save(save_name)
        sleep(150)
        cmd = 'tasklist|grep "FactoryGame"'
        tasklist = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
        output = tasklist.communicate()[0]
        print(output)
    print('Satisfactory is closed')


if __name__ == "__main__":
    sleep(10)
    parser = argparse.ArgumentParser()
    parser.add_argument('-s', '--save', type=str, default='')
    parser.add_argument('-p', '--process', action='store_true')
    args = parser.parse_args()
    if args.save != '' and not args.process:
        from_git_to_git_save(args.save)
    elif args.save != '' and args.process:
        process(args.save)
    else:
        print('Please specify save name')
