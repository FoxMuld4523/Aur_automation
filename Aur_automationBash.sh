#!/bin/bash
cyan='\033[0;36m'
nc=$'\033[0m'
clear
echo 'Загрузка'
sleep 0.5
echo 'Загрузка.'
sleep 0.5
echo 'Загрузка..'
sleep 0.5
echo 'Загрузка...'
sleep 0.5
ascii=$(cat << 'Eof'
    _   _   _ ____                _                        _   _            
   / \ | | | |  _ \    __ _ _   _| |_ ___  _ __ ___   __ _| |_(_) ___  _ __ 
  / _ \| | | | |_) |  / _` | | | | __/ _ \| '_ ` _ \ / _` | __| |/ _ \| '_ \
 / ___ \ |_| |  _ <  | (_| | |_| | || (_) | | | | | | (_| | |_| | (_) | | | |
/_/   \_\___/|_| \_\  \__,_|\__,_|\__\___/|_| |_| |_|\__,_|\__|_|\___/|_| |_|
Eof
)
readme=$(cat << 'Eof'
Данный скрипт был создан для автоматизации установки AUR-помошников 
А так же для новичков
Или для быстрой настройки Арч линукса после чистой установки
Eof
)
while true; do
    clear
    printf "${cyan}%s${nc}\n" "$ascii"
    echo "[1] Установка AUR"
    echo "[2] Настройки (Частично в разработке...)"
    echo "[3] Опции"
    echo "[4] Как пользоваться скриптом?"
    echo "[0] Выход"
    read -r -p "" choise
    if [[ "$choise" == "1" ]]; then
	    while true; do
	    echo "Что установить?"
	    echo "[1] YAY"
	    echo "[2] PARU"
	    echo "[3] ОБА"
	    echo "[0] Выход"
	    read -r -p "" install
	    if [[ "$install" == "1" ]]; then
	    	if ! sudo pacman -S git base-devel --needed --noconfirm; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! cd ~; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! rm -rf ~/yay; then
			echo "Ошибка! Возвращяю в главное меню..."
			sleep 2
			break
		fi
		if ! git clone https://aur.archlinux.org/yay.git; then
			echo "Ошибка! Возвращяю в главное меню..."
			sleep 2
			break
		fi
		if ! cd ~/yay; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! makepkg -si --noconfirm; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		echo "Выполнено! Возвращаю в главное меню..."
		sleep 2
		break
	    fi
	    if [[ "$install" == "2" ]]; then
		if ! sudo pacman -S git base-devel --needed --noconfirm; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! cd ~; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! rm -rf ~/paru; then
			echo "Ошибка! Возвращяю в главное меню..."
			sleep 2
			break
		fi
		if ! git clone https://aur.archlinux.org/paru.git; then
			echo "Ошибка! Возвращяю в главное меню..."
			sleep 2
			break
		fi
		if ! cd ~/paru; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! makepkg -si --noconfirm; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break

		fi
		echo "Выполнено! Возвращаю в главное меню..."
		sleep 2
		break

	    fi
	    if [[ "$install" == "3" ]]; then
		if ! sudo pacman -S base-devel git --needed --noconfirm; then
			echo "Ошибка! Возвращаю в главное меню..."
			sleep 2
			break
		fi 
		if ! cd ~; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! rm -rf ~/yay; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! git clone https://aur.archlinux.org/yay.git; then
		    echo "Ошибка! Возвращяю в главное меню..."
		    sleep 2
		    break
		fi
		if ! cd ~/yay; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! makepkg -si --noconfirm; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		cd ~
		if ! rm -rf ~/paru; then
		    echo "Ошибка! Возвращяю в главное меню..."
		    sleep 2
		    break
		fi
		if ! git clone https://aur.archlinux.org/paru.git; then
		    echo "Ошибка! Возвращяю в главное меню..."
		    sleep 2
		    break
		fi
		if ! cd ~/paru; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		if ! makepkg -si --noconfirm; then
		    echo "Ошибка! Возвращаю в главное меню..."
		    sleep 2
		    break
		fi
		echo "Выполнено! Возвращаю в главное меню..."
		sleep 2
		break
	    fi
	    if [[ "$install" == "0" ]]; then
		    echo "Возвращаю в главное меню..."
		    sleep 1
		    break
	    fi
    	    done
    fi
    if [[ "$choise" == "2" ]]; then
	    while true; do
	        clear
		echo "Настройки:"
		echo "[1] Удаление сборочного кода"
		echo "[2] Полное подтверждение при установки AUR (В разработке...)"
		echo "[3] Логирование ошибок в ~/logs (В разработке...)"
		echo "[0] Выход"
		read -r -p "" settings
	    	if [[ "$settings" == "1" ]]; then
		    if ! rm -rf ~/yay ~/paru; then
			    echo "Ошибка! возвращаю в меню..."
			    continue
		    fi
		    echo "Успешно!"
		    sleep 2
		    continue
		fi
		if [[ "$settings" == "0" ]]; then
		    break
		fi
	    done

    fi
    if [[ "$choise" == "3" ]]; then
        while true; do
	    clear
	    echo "Опции:"
	    echo "[1] Установка базовых зависимостей для установки (base-devel, git)"
	    echo "[2] Вывод установлен ли какой-либо AUR"
	    echo "[3] Удаление AUR"
	    echo "[4] Очистка от кэша AUR"
	    echo "[0] Выход"
	    read -r -p "" options
	    if [[ "$options" == "1" ]]; then
		    if ! sudo pacman -S base-devel git --needed --noconfirm; then
			    echo "Ошибка! Возвращаю обратно в меню..."
			    sleep 2
			    continue
		    fi
		    continue
			
	    fi
	    if [[ "$options" == "2" ]]; then
		    echo "Внимание! Если в выводе появилась путь до папки"
		    sleep 1
		    echo "Например: /usr/bin/yay"
		    sleep 1
		    echo "То значит этот AUR есть на вашем устройстве"
		    sleep 2
		    echo "Проверка YAY..."
		    sleep 1
		    if ! command -v yay; then
			    echo "YAY не установлен на вашем устройстве"
			    sleep 1
		    fi
		    echo "Проверка PARU..."
		    sleep 1
		    if ! command -v paru; then
		            echo "PARU не установлен на вашем устройстве"
			    sleep 1
		    fi
		    sleep 5
		    continue
	    fi
	    if [[ "$options" == "3" ]]; then
	        while true; do
		    clear
		    echo "Какой AUR вы хотите удалить?"
		    echo "[1] YAY"
		    echo "[2] PARU"
		    echo "[3] ОБА"
		    echo "[0] Выход"
		    read -r -p "" del_aur
		    if [[ "$del_aur" == "1" ]]; then
			    echo "Удаление YAY..."
			    sleep 2
			    if ! sudo pacman -Rns yay --noconfirm; then
				    echo "Ошибка! Возвращаю в меню..."
				    sleep 2
				    continue
			    fi
			    echo "Успешно!"
			    sleep 2
			    break
		    fi
		    if [[ "$del_aur" == "2" ]]; then
			    echo "Удаление PARU..."
			    sleep 2
			    if ! sudo pacman -Rns paru --noconfirm; then
				    echo "Ошибка! Возвращаю в меню..."
				    sleep 2
				    continue
			    fi
			    echo "Успешно!"
			    sleep 2
			    break
		    fi
		    if [[ "$del_aur" == "3" ]]; then
			    echo "Удаление YAY..."
			    sleep 2
			    if ! sudo pacman -Rns yay --noconfirm; then
				    echo "Ошибка! Возвращаю в меню..."
				    sleep 2
				    continue
			    fi
			    echo "YAY успешно удален!"
			    sleep 2
			    echo "Удаление PARU..."
			    sleep 2
			    if ! sudo pacman -Rns paru; then
				    echo "Ошибка! Возвращяю в меню..."
				    sleep 2
				    continue
			    fi
			    echo "Успешно удалены YAY и PARU"
			    sleep 2
			    break
		    fi
		    if [[ "$del_aur" == "0" ]]; then
			    break
		    fi
		done
	    
	    fi
	    if [[ "$options" == "4" ]]; then
		if ! yay -Sca --noconfirm; then
			echo "Ошибка! Возвращяю в меню..."
			sleep 2
			continue
		fi
		if ! paru -Sca --noconfirm; then
			echo "Ошибка! Возвращяюсь в меню..."
			sleep 2
			continue
		fi
		echo "Успешно!"
		sleep 2
		continue
	    fi
	    if [[ "$options" == "0" ]]; then
		    break
	    fi
	done
    fi
    if [[ "$choise" == "4" ]]; then
        printf "$readme"
	sleep 10
	continue

    fi
    if [[ "$choise" == "0" ]]; then
	    break
    fi
done

