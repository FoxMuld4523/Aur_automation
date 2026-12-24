import os
import time
import sys
while True:
    acsii = r"""
         _         _          ____       _   _   _                 
        / \  _   _| |_ ___   / ___|  ___| |_| |_(_)_ __   __ _ ___ 
       / _ \| | | | __/ _ \  \___ \ / _ \ __| __| | '_ \ / _` / __|
      / ___ \ |_| | || (_) |  ___) |  __/ |_| |_| | | | | (_| \__ \
     /_/   \_\__,_|\__\___/  |____/ \___|\__|\__|_|_| |_|\__, |___/
                                                        |___/     
        """
    os.system("clear")
    print(acsii)
    print("[1] Начать настройку")
    print("[2] О программе")
    print("[3] Опции")
    print("[4] Выход")
    answer = int(input())
    if answer == 1:
        while True:
            os.system("clear")
            print("ВНИМАНИЕ! Данный раздел начинает базовую настройку Арч линукса для стандартной работы")
            print("Вы уверенны, что хотите продолжить? [Y/N]")
            confirm = input()
            if confirm in ["Y", "y", "Yes", "yes", "YES"]:
                os.system("sudo pacman -S nvidia-utils base-devel git --needed --noconfirm")
                print("Выполнено!")
                time.sleep(2)
                os.system("clear")
                break
            if confirm in ["N", "n", "No", "no", "NO"]:
                print("Отмена...")
                time.sleep(2)
                os.system("clear")
                break
            else:
                print("Непредвиденный сценарий ответа")
                time.sleep(2)
                os.system("clear")
                continue
    if answer == 2:
        os.system("clear")
        README = """
        Данная программа была созданна для личной автоматической настройки Arch Linux 
        Так же имеет в себе функции установки приложений для повседневной работы или работы с андроид устройствами для их прошивки
        Если это кто-то читает, то пусть знает, что в скором времени возможно выйдет универсальный скрипт для арч линукса
        и на данный момент этот скрипт не предназначен для широкого использования и может не подойти каждому
        """
        print(README)
        time.sleep(20)
        os.system("clear")
        continue

    if answer == 3:
        while True:
            os.system("clear")
            print("ОПЦИИ:")
            print("[1] Установить софт для ежедневного использования")
            print("[2] Установить AUR пакетный менеджер")
            print("[3] Установить софт для работы с техникой, файлами и ОС")
            print("[4] Установить Zapret-ds-yt от Sergeydigl3")
            print("[5] Сменить оболочку на fish")
            print("[6] Список устанавлеемых приложений из опций")
            print("[7] Выход")
            options = int(input())
            if options == 1:
                os.system("sudo pacman -S obsidian libreoffice-still gwenview telegram-desktop discord vlc ark chromium qbittorrent --needed --noconfirm")
                print("Выполнено")
                time.sleep(2)
                os.system("clear")
                continue
            if options == 2:
                while True:
                    os.system("clear")
                    print('Внимание! Для корректной работы, файл "Aur automation" должен быть в той же папке что и этот скрипт')
                    print("Если этот файла нет в директории, переместите его в ту же директорию, что и этот скрипт")
                    aur = input("Вы хотите продолжить? [Д/Н]")
                    if aur in ["Д", "д", "да", "ДА", "Да"]:
                        os.system("./Aur_automation")
                        os.system("clear")
                        break
                    elif aur in ["Н", "н", "Нет", "НЕТ", "нет"]:
                        break
                    else:
                        print("Некоректный ответ")
                        time.sleep(2)
                        os.system("clear")
                        continue
            if options == 3:
                os.system("sudo pacman -S base-devel git android-tools --needed --noconfirm")
                print("Выполнено")
                time.sleep(2)
                os.system("clear")
                continue
            if options == 4:
                print("Проверка и установка зависимостей...")
                os.system("sudo pacman -S base-devel git --needed --noconfirm")
                os.system("git clone https://github.com/Sergeydigl3/zapret-discord-youtube-linux.git && cd zapret-discord-youtube-linux && ./service.sh download-deps --default")
                print('Выполнено! Для запуска, перейдите в папку с zapret и введите "./service.sh"')
                time.sleep(5)
                os.system("clear")
                continue
            if options == 5:
                while True:
                    os.system("clear")
                    print("Установка fish...")
                    print("После установки сменить стандартное окружение терминала на fish? [Д/Н]")
                    answer = input()
                    if answer in ["Д", "д", "Да", "да", "ДА"]:
                        os.system("sudo pacman -S fish --noconfirm")
                        os.system("chsh -s $(which fish)")
                        print("Выполнено!")
                        time.sleep(2)
                        os.system("clear")
                        break
                    elif answer in ["Н", "н", "Нет", "НЕТ", "нет"]:
                        print("Отмена...")
                        time.sleep(2)
                        os.system("clear")
                        break
            if options == 6:
                while True:
                    os.system("clear")
                    print("Что именно хотите увидеть?")
                    print('[1] Приложения из раздела "Софт для ежедневного использования"')
                    print('[2] Приложения из раздела "Софт для работы с техникой, файлами и ОС"')
                    print('[3] Команды при установке Zapret от Sergeydigl3')
                    print("[4] Выход")
                    commands = int(input())
                    if commands == 1:
                        print("obsidian libreoffice-still gwenview telegram-desktop discord vlc ark chromium qbittorrent")
                        time.sleep(10)
                        os.system("clear")
                        continue
                    elif commands == 2:
                        print("base-devel git android-tools")
                        time.sleep(5)
                        os.system("clear")
                        continue
                    elif commands == 3:
                        print("1. sudo pacman -S base-devel git --needed --noconfirm")
                        print("2. git clone https://github.com/Sergeydigl3/zapret-discord-youtube-linux.git")
                        print("3. cd zapret-discord-youtube-linux")
                        print("4. ./service.sh download-deps --default")
                        time.sleep(10)
                        os.system("clear")
                        continue
                    elif commands == 4:
                        os.system("clear")
                        break
                    else:
                        print("Неккоректно выбрана категория")
                        time.sleep(2)
                        os.system("clear")
                        continue
            if options == 7:
                os.system("clear")
                break
    if answer == 4:
        os.system("clear")
        sys.exit(0)