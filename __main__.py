"""CLI: python __main__.py"""

from src.weather_validator.validator import (
    find_in_file,
    find_in_text,
    find_in_url,
    is_weather,
)


def main() -> None:
    """Главный цикл консольного меню."""
    while True:
        print("\n1) Проверить строку")
        print("2) Найти в тексте")
        print("3) Найти в файле")
        print("4) Найти по URL")
        print("0) Выход")
        choice = input("Выбор: ").strip()

        if choice == "0":
            break
        if choice == "1":
            print("Валидно:", is_weather(input("Строка: ")))
        elif choice == "2":
            print("Найдено:", find_in_text(input("Текст: ")))
        elif choice == "3":
            print("Найдено:", find_in_file(input("Путь: ")))
        elif choice == "4":
            print("Найдено:", find_in_url(input("URL: ")))
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
