# * `hw03.py` — Утиліта для візуалізації структури директорій (з кольоровим виводом).

import sys
from pathlib import Path
from colorama import Fore, Style, init

# Ініціалізація colorama для Windows (автоматичне скидання кольору)
init(autoreset=True)

def visualize_directory_structure(directory_path, indent=""):
    try:
        path = Path(directory_path)
        
        # Перевірка, чи існує шлях і чи це директорія
        if not path.exists():
            print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не існує.")
            return
        if not path.is_dir():
            print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не є директорією.")
            return

        # Отримуємо список усіх елементів та сортуємо їх (папки спочатку)
        items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))

        for item in items:
            if item.is_dir():
                # Виводимо папку синім кольором
                print(f"{indent}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
                # Рекурсивний виклик для піддиректорій з додаванням відступу
                visualize_directory_structure(item, indent + "    ")
            else:
                # Виводимо файл зеленим кольором
                print(f"{indent}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")

    except PermissionError:
        print(f"{indent}{Fore.RED}⚠ Відмовлено в доступі до: {directory_path}")
    except Exception as e:
        print(f"{Fore.RED}Сталася помилка: {e}")

def main():
    # Перевірка, чи передано аргумент командного рядка
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Використання: python hw03.py /шлях/до/директорії")
        return

    target_directory = sys.argv[1]
    
    # Виводимо назву кореневої папки
    root_path = Path(target_directory)
    if root_path.is_dir():
        print(f"{Fore.MAGENTA}📦 {root_path.name}")
    
    visualize_directory_structure(target_directory, indent=" ")

if __name__ == "__main__":
    main()
