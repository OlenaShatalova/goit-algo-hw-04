"""
Завдання 1: Рекурсивне копіювання файлів та сортування за розширенням.

Використання:
    python task_1.py <вихідна_директорія> [директорія_призначення]

Якщо директорія призначення не вказана — використовується 'dist'.
"""

import argparse
import shutil
from pathlib import Path


def parse_args() -> tuple[Path, Path]:
    """
    Читає аргументи з командного рядка.

    Користувач запускає скрипт так:
        python task_1.py ./фото ./результат

    Якщо другий аргумент не вказано — за замовчуванням береться папка 'dist'.
    Повертає два Path-об'єкти: звідки копіювати і куди.
    """
    parser = argparse.ArgumentParser(
        description="Рекурсивно копіює файли та сортує їх за розширенням."
    )
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",           # '?' означає: аргумент необов'язковий
        default=Path("dist"),
        help="Шлях до директорії призначення (за замовчуванням: dist)",
    )
    args = parser.parse_args()
    return args.source, args.destination


def copy_files(source: Path, destination: Path) -> None:
    """
    Рекурсивно обходить папку source і копіює кожен файл
    у піддиректорію destination/<розширення>/.

    Наприклад: photo.jpg потрапить у destination/jpg/photo.jpg

    Якщо в різних підпапках є два файли з однаковою назвою,
    другий отримає суфікс: photo_1.jpg, photo_2.jpg тощо.
    """
    # Отримуємо список всього вмісту поточної теки.
    # Якщо немає прав доступу — виводимо помилку і виходимо з функції.
    try:
        items = list(source.iterdir())
    except PermissionError:
        print(f"[ПОМИЛКА] Немає доступу до директорії: {source}")
        return
    except OSError as e:
        print(f"[ПОМИЛКА] Не вдалося прочитати директорію {source}: {e}")
        return

    for item in items:
        try:
            if item.is_dir():
                copy_files(item, destination)

            elif item.is_file():
                # Визначаємо розширення файлу.
                # item.suffix дає '.jpg', .lstrip('.') прибирає крапку → 'jpg'.
                # Якщо розширення немає (наприклад файл 'README') — ставимо 'no_extension'.
                ext = item.suffix.lstrip(".").lower() or "no_extension"

                # Формуємо шлях до цільової теки: destination/jpg/
                target_dir = destination / ext

                # Створюємо теку, якщо її ще немає.
                # parents=True — створює всі проміжні папки.
                # exist_ok=True — не кидає помилку, якщо папка вже є.
                target_dir.mkdir(parents=True, exist_ok=True)

                # Формуємо повний шлях до майбутнього файлу.
                target_file = target_dir / item.name

                # Якщо файл з такою назвою вже існує — додаємо числовий суфікс,
                # щоб не затерти попередній файл.
                # Наприклад: main.py → main_1.py → main_2.py
                counter = 1
                while target_file.exists():
                    target_file = target_dir / f"{item.stem}_{counter}{item.suffix}"
                    counter += 1

                # Копіюємо файл. copy2 також копіює метадані (дата зміни тощо).
                shutil.copy2(item, target_file)
                print(f"[СКОПІЙОВАНО] {item}  →  {target_file}")

        except PermissionError:
            print(f"[ПОМИЛКА] Немає доступу до файлу: {item}")
        except shutil.SameFileError:
            # Спрацьовує, якщо source і destination — одна й та сама тека.
            print(f"[ПРОПУЩЕНО]   Вихідний та цільовий файл збігаються: {item}")
        except OSError as e:
            print(f"[ПОМИЛКА] Не вдалося скопіювати {item}: {e}")


def main() -> None:
    # Отримуємо шляхи з командного рядка.
    source, destination = parse_args()

    # Перевіряємо, що вихідна тека існує.
    if not source.exists():
        print(f"[ПОМИЛКА] Вихідна директорія не існує: {source}")
        return

    # Перевіряємо, що це саме тека, а не файл.
    if not source.is_dir():
        print(f"[ПОМИЛКА] '{source}' не є директорією.")
        return

    # Створюємо теку призначення заздалегідь (якщо її ще немає).
    try:
        destination.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"[ПОМИЛКА] Не вдалося створити директорію призначення: {e}")
        return

    print(f"Копіювання з '{source}' до '{destination}'...\n")
    copy_files(source, destination)
    print("\nГотово!")


if __name__ == "__main__":
    main()