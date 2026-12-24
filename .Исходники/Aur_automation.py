import os
import subprocess
import time
import sys
while True:
    os.system("clear")
    ascii = r"""
        _   _   _ ____                _                        _   _             
       / \ | | | |  _ \    __ _ _   _| |_ ___  _ __ ___   __ _| |_(_) ___  _ __  
      / _ \| | | | |_) |  / _` | | | | __/ _ \| '_ ` _ \ / _` | __| |/ _ \| '_ \ 
     / ___ \ |_| |  _ <  | (_| | |_| | || (_) | | | | | | (_| | |_| | (_) | | | |
    /_/   \_\___/|_| \_\  \__,_|\__,_|\__\___/|_| |_| |_|\__,_|\__|_|\___/|_| |_|
    """
    print(ascii)
    print("[1] Что это за скрипт")
    print("[2] Установить AUR")
    print("[3] Что выполняет этот скрипт")
    print("[4] Опции")
    print("[5] Выход")
    print("Для выбора предоставленного функционала введите в поле число:")
    answer = int(input())
    text_from_README = """
    Данный скрипт предназначался для автоматизации сборки AUR репозиториев и нацелен на людей только перешедших на линукс
    """
    if answer == 1:
        os.system("clear")
        print(text_from_README)
        time.sleep(5)
        os.system("clear")
        continue
    if answer == 2:
        while True:
            os.system("clear")
            print("Какой AUR-репозитории хотите установить?")
            print("[1] YAY")
            print("[2] PARU")
            print("[3] Оба")
            print("[4] Выйти")
            aur = int(input())
            if aur == 1:
                os.system("sudo pacman -S base-devel git --needed --noconfirm")
                os.system("git clone https://aur.archlinux.org/yay.git")
                os.system("cd yay && makepkg -si --noconfirm --needed")
                print("Выполнено!")
                time.sleep(3)
                os.system("clear")
                break
            if aur == 2:
                os.system("sudo pacman -S base-devel git --needed --noconfirm")
                os.system("git clone https://aur.archlinux.org/paru.git")
                os.system("cd paru && makepkg -si --noconfirm --needed")
                print("Выполнено!")
                time.sleep(3)
                os.system("clear")
                break
            if aur == 3:
                os.system("sudo pacman -S base-devel git --needed --noconfirm")
                os.system("git clone https://aur.archlinux.org/yay.git")
                os.system("cd yay && makepkg -si --noconfirm --needed")
                os.system("git clone https://aur.archlinux.org/paru.git")
                os.system("cd paru && makepkg -si --noconfirm --needed")
                print("Выполнено!")
                break
            elif delete == 4:
                break
            else:
                print("Некорректно выбрана опция")
                continue
    commands = """
Данный скрипт скачивает нужные пакет инструментов для скачивания и установки
После, скачивает сам репозиторий, затем переходить в директорию (папка проще говоря) и устанавливает из нее и заканчивает работу
"""
    if answer == 3:
        print(commands)
        time.sleep(10)
        os.system("clear")
        continue

    if answer == 4:
        while True:
            os.system("clear")
            print("ОПЦИИ:")
            print("[1] Очистить кэш старых пакетов")
            print("[2] Обновить систему")
            print("[3] Предварительная установка необходимых пакетов")
            print("[4] Удаление AUR-репозиторий")
            print("[5] Выход")
            settings = int(input())
            if settings == 1:
                os.system("sudo pacman -Scc")
                print("Выполнено!")
                time.sleep(3)
                continue
            if settings == 2:
                os.system("sudo pacman -Syu")
                print("ВНИМАНИЕ! Система обновилась")
                time.sleep(3)
                print("После обновления прождите минимум 10 минут, что бы все изменения применились")
                time.sleep(3)
                print("В случае игнорирования, вы принимаете тот факт что после обновления система может сломаться")
                time.sleep(3)
                print("И так же разработчик не несет ответственности за вашу систему!")
                time.sleep(3)
                continue
            if settings == 3:
                os.system("sudo pacman -S base-devel git --needed --noconfirm")
                print("Выполнено!")
                time.sleep(3)
                continue
            if settings == 4:
                while True:
                    os.system("clear")
                    print("Какой хотите репозиторий(и) хотите удалить?")
                    print("[1] YAY")
                    print("[2] PARU")
                    print("[3] Оба")
                    print("[4] Выйти")
                    delete = int(input())
                    if delete == 1:
                        os.system("sudo pacman -Rns yay ")
                        os.system("rm -rf ~/.cache/yay ~/.config/yay")
                        print("Выполнено!")
                        time.sleep(3)
                        break
                    if delete == 2:
                        os.system("sudo pacman -Rns paru ")
                        os.system("rm -rf ~/.cache/paru ~/.config/paru")
                        print("Выполнено!")
                        time.sleep(3)
                        break
                    if delete == 3:
                        os.system("sudo pacman -Rns paru ")
                        os.system("rm -rf ~/.cache/paru ~/.config/paru")
                        os.system("sudo pacman -Rns yay ")
                        os.system("rm -rf ~/.cache/yay ~/.config/yay")
                        print("Выполнено!")
                        time.sleep(3)
                        break
                    elif delete == 4:
                        break
                    else:
                        print("Некорректно выбрана опция")
                        continue
            if settings == 5:
                os.system("clear")
                break
    elif answer == 5:
        os.system("clear")
        sys.exit(0)
    else:
        print("Некорректно выбрана опция")
        continue
