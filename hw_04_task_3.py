import sys
from pathlib import Path
from colorama import Fore, Style, init

# Ініціалізуємо colorama для коректного виводу кольорів у Windows
init(autoreset=True)

def print_dir_structure(directory: Path, indent: str = ""):
    """Рекурсивно виводить структуру директорії з кольорами."""
    for item in directory.iterdir():
        if item.is_dir():
            print(f"{indent}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
            # Рекурсивно виводимо вміст піддиректорії з більшим відступом
            print_dir_structure(item, indent + "    ")
        else:
            print(f"{indent}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")


def main():
    # Перевіряємо, чи користувач передав шлях до директорії
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: не вказано шлях до директорії!{Style.RESET_ALL}")
        print("Приклад використання: python hw_04_task_3.py /шлях/до/вашої/директорії")
        sys.exit(1)

    # Отримуємо шлях із аргументів командного рядка
    path_str = sys.argv[1]
    path = Path(path_str)

    # Перевіряємо, чи шлях існує і є директорією
    if not path.exists():
        print(f"{Fore.RED}Помилка: шлях '{path}' не існує!{Style.RESET_ALL}")
        sys.exit(1)
    if not path.is_dir():
        print(f"{Fore.RED}Помилка: шлях '{path}' не є директорією!{Style.RESET_ALL}")
        sys.exit(1)

    # Виводимо заголовок
    print(f"{Fore.YELLOW}📦 Структура директорії: {path.resolve()}{Style.RESET_ALL}\n")
    print_dir_structure(path)


if __name__ == "__main__":
    main()

# Команда для виводу всіх піддиректорій та файлів у директорії goit-pycore-hw-04
#python hw_04_task_3.py C:\Users\wowan\Downloads\goit-pycore-hw-04