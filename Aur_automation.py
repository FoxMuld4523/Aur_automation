import os
import time
import sys
import subprocess
"""
Немного о себе:
Я только начинаю изучать Python и Bash и не смогу наилучший код писать
А этот скрипт писал по своим знаниям и понимаю Python (т.е почти вся база)
"""

ascii_Aur = r"""
    _   _   _ ____                _                        _   _             
   / \ | | | |  _ \    __ _ _   _| |_ ___  _ __ ___   __ _| |_(_) ___  _ __  
  / _ \| | | | |_) |  / _` | | | | __/ _ \| '_ ` _ \ / _` | __| |/ _ \| '_ \ 
 / ___ \ |_| |  _ <  | (_| | |_| | || (_) | | | | | | (_| | |_| | (_) | | | |
/_/   \_\___/|_| \_\  \__,_|\__,_|\__\___/|_| |_| |_|\__,_|\__|_|\___/|_| |_|
"""

README = '''
Консольный скрипт-помошник для автоматической установки AUR-помощников по типу yay или paru
Проект написан на Python и Bash
Данный скрипт написан на Python
'''
while True:
    os.system("clear")
    print(ascii_Aur)
    print("[1] Установка AUR")
    print("[2] Настройки")
    print("[3] Опции")
    print("[4] Как пользоваться скриптом?")
    print("[0] Выход")
    answer = input()
    if answer == "1":
        while True:
            os.system("clear")
            print("Какой AUR-репозитории хотите установить?")
            print("[1] YAY")
            print("[2] PARU")
            print("[3] Оба")
            print("[0] Выйти")
            aur = input()
            if aur == "1":
                try:
                    subprocess.run("sudo pacman -S base-devel git --needed --noconfirm", shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("rm -rf ~/yay", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("git clone https://aur.archlinux.org/yay.git", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("makepkg -si --noconfirm", cwd=os.path.expanduser("~/yay"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                print("Выполнено!")
                time.sleep(2)
                break
            if aur == "2":
                try:
                    subprocess.run("sudo pacman -S base-devel git --needed --noconfirm", shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("rm -rf ~/paru", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("git clone https://aur.archlinux.org/paru.git", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(3)
                    break
                try:
                    subprocess.run("makepkg -si --noconfirm", cwd=os.path.expanduser("~/paru"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                print("Успешно!")
                time.sleep(3)
                os.system("clear")
                break
            if aur == "3":
                try:
                    subprocess.run("sudo pacman -S base-devel git --needed --noconfirm", shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("rm -rf ~/yay", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("git clone https://aur.archlinux.org/yay.git", cwd=os.path.expanduser("~"),shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    break
                try:
                    subprocess.run("makepkg -si --noconfirm", cwd=os.path.expanduser("~/yay"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(5)
                    break
                try:
                    subprocess.run("rm -rf ~/paru", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(5)
                    break
                try:
                    subprocess.run("git clone https://aur.archlinux.org/paru.git", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(5)
                    break
                try:
                    subprocess.run("makepkg -si --noconfirm", cwd=os.path.expanduser("~/paru"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(5)
                    break
                print("Выполнено!")
                break
            elif aur == "0":
                break
            else:
                print("Некорректно выбрано значение")
                continue
    elif answer == "2":
        while True:
            os.system("clear")
            print("Настройки:")
            print("[1] Удаление сборочного кода")
            print("[2] Полное подтверждение при установке AUR (В разработке)")
            print("[3] Логирование ошибок в ~/logs (В разработке...)")
            print("[0] Выход")
            settings = input("")
            if settings == "1":
                print("Удаление сборочного кода...")
                try:
                    subprocess.run("rm -rf ~/yay", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("При удалении папки ~/yay произошла ошибка! Возвращаю обратно в меню...")
                    time.sleep(3)
                    continue
                try:
                    subprocess.run("rm -rf ~/paru", cwd=os.path.expanduser("~"), shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("При удалении папки ~/paru произошла ошибка! Возвращаю обратно в меню...")
                    time.sleep(3)
                    continue
                print("Выполнено!")
            elif settings == "2":
                print("Данная функция еще в разработке, она пока недоступна")
                time.sleep(3)
                continue
            elif settings == "3":
                print("Данная функция еще в разработке, она пока недоступна")
                time.sleep(3)
                continue
            elif settings == "0":
                break
            else:
                print("Некорректно выбрано значение")
                time.sleep(2)
                continue
    elif answer == "3":
        while True:
            os.system("clear")
            print("ОПЦИИ:")
            print("[1] Установка базовых зависимостей для установки AUR")
            print("[2] Проверка на наличие AUR")
            print("[3] Удаление AUR")
            print("[4] Очистка от кэша AUR")
            print("[0] Выход")
            options = input()
            if options == "1":
                try:
                    subprocess.run("sudo pacman -S base-devel git", shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    continue
                print("Выполнено!")
                time.sleep(2)
                continue
            elif options == "2":
                print("Внимание! Если в выводе появился путь до папки")
                time.sleep(1)
                print('Например: "/usr/bin/yay"')
                time.sleep(1)
                print("То значит этот помощник уже есть на вашем устройстве")
                time.sleep(3)
                print("Проверка YAY...")
                try:
                    subprocess.run("command -v yay", shell=True, check=True)
                    time.sleep(5)
                except subprocess.CalledProcessError:
                    print("YAY не установлен на вашем устройстве")
                    time.sleep(3)
                print("Проверка PARU...")
                try:
                    subprocess.run("command -v paru", shell=True, check=True)
                    time.sleep(5)
                except subprocess.CalledProcessError:
                    print("PARU не установлен на вашем устройстве")
                    time.sleep(3)
                continue
            elif options == "3":
                while True:
                    os.system("clear")
                    print("Какой AUR вы хотите удалить?")
                    print("[1] YAY")
                    print("[2] PARU")
                    print("[3] Оба")
                    print("[4] Выход")
                    delete_AUR = input("")
                    if delete_AUR == "1":
                        print("Удаление YAY...")
                        try:
                            subprocess.run("sudo pacman -Rns yay", shell=True, check=True)
                        except subprocess.CalledProcessError:
                            print("Ошибка! Возращаю в меню...")
                            time.sleep(5)
                            continue
                        print("Выполнено!")
                        time.sleep(2)
                        break
                    elif delete_AUR == "2":
                        print("Удаление PARU...")
                        try:
                            subprocess.run(" sudo pacman -Rns paru",shell=True, check=True)
                        except subprocess.CalledProcessError:
                            print("Ошибка! Возвращяю в меню...")
                            time.sleep(5)
                            continue
                        print("Выполнено!")
                        time.sleep(2)
                        break
                    elif delete_AUR == "3":
                        print("Удаление YAY...")
                        try:
                            subprocess.run("sudo pacman -Rns yay", shell=True, check=True)
                        except subprocess.CalledProcessError:
                            print("Ошибка! Возращаю в меню...")
                            time.sleep(5)
                            continue
                        print("Удаление PARU...")
                        try:
                            subprocess.run("sudo pacman -Rns paru", shell=True, check=True)
                        except subprocess.CalledProcessError:
                            print("Ошибка! Возвращяю в меню...")
                            time.sleep(5)
                            continue
                        print("Выполнено!")
                        time.sleep(2)
                        break
                    elif delete_AUR == "4":
                        break
                    else:
                        print("Введено некорректное значение")
                        time.sleep(2)
                        continue
            elif options == "4":
                try:
                    subprocess.run("sudo pacman -Scc", shell=True, check=True)
                except subprocess.CalledProcessError:
                    print("Ошибка! Возвращаю в меню...")
                    time.sleep(2)
                    continue
            elif options == "0":
                break
            else:
                print("Введено некорректное значение")
                time.sleep(2)
                continue
    elif answer == "4":
        print(README)
        time.sleep(15)
        continue
    elif answer == "0":
        os.system("clear")
        sys.exit(0)
    else:
        print("Некорректно выбрано значение")
        time.sleep(2)
        continue
