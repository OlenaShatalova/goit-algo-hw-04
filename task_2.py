"""
Завдання 2: Фрактал «Сніжинка Коха».
"""

import argparse
import turtle


def koch_curve(t: turtle.Turtle, order: int, size: float) -> None:
    """
    Рекурсивно малює один сегмент кривої Коха.

    Базовий випадок (order == 0): просто рухаємось вперед — пряма лінія.
    Рекурсивний випадок: ділимо відрізок на 3 частини і над середньою
    будуємо «зубець» рівностороннього трикутника.

    :param t:     Об'єкт turtle для малювання.
    :param order: Рівень рекурсії (0 — пряма лінія).
    :param size:  Довжина поточного сегмента.
    """
    if order == 0:
        # Базовий випадок: малюємо пряму лінію
        t.forward(size)
    else:
        step = size / 3  # кожна з 4 частин — третина поточного відрізка
        koch_curve(t, order - 1, step)  # ліва частина
        t.left(60)
        koch_curve(t, order - 1, step)  # ліва сторона зубця
        t.right(120)
        koch_curve(t, order - 1, step)  # права сторона зубця
        t.left(60)
        koch_curve(t, order - 1, step)  # права частина


def draw_snowflake(order: int, size: float = 300) -> None:
    """
    Малює повну сніжинку Коха — три криві Коха на сторонах
    рівностороннього трикутника, повернуті одна від одної на 120°.

    :param order: Рівень рекурсії.
    :param size:  Довжина сторони базового трикутника.
    """
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха — рівень {order}")
    screen.bgcolor("#FF8856")
    screen.tracer(0)  # вимикаємо покрокову анімацію — малюємо одразу

    t = turtle.Turtle()
    t.speed(0)
    t.color("black")
    # Товщина лінії в пікселях. Збільш число, щоб лінія була товщою, наприклад pensize(3).
    t.pensize(2)
    t.hideturtle()  # ховаємо значок черепахи

    # Початкова позиція черепахи — лівий кут сніжинки.
    # goto(-size / 2, size / 3) центрує фігуру по горизонталі та трохи піднімає вгору.
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    # Малюємо три сторони трикутника, кожна — крива Коха
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)  # повертаємо на 120° для наступної сторони

    screen.update()   # відображаємо все одразу після tracer(0)
    screen.mainloop() # тримаємо вікно відкритим


def get_level_from_user() -> int:
    """Інтерактивний запит рівня рекурсії з валідацією вводу."""
    while True:
        try:
            level = int(input("Введіть рівень рекурсії (0–7): "))
            if 0 <= level <= 7:
                return level
            print("Будь ласка, введіть число від 0 до 7.")
        except ValueError:
            print("Невірний ввід. Введіть ціле число.")


def parse_args() -> int | None:
    """Читає аргумент --level з командного рядка."""
    parser = argparse.ArgumentParser(description="Сніжинка Коха")
    parser.add_argument(
        "--level",
        type=int,
        default=None,
        help="Рівень рекурсії (0–7). Якщо не вказано — запитується інтерактивно.",
    )
    return parser.parse_args().level


def main() -> None:
    level = parse_args()

    # Якщо --level не передали — питаємо у користувача
    if level is None:
        level = get_level_from_user()
    elif not (0 <= level <= 7):
        # Якщо передали --level, але значення поза діапазоном
        print("Рівень має бути від 0 до 7.")
        return

    print(f"Малюємо сніжинку Коха рівня {level}...")

    # Щоб збільшити сніжинку — збільш параметр size при виклику draw_snowflake().
    # Наприклад: draw_snowflake(order=level, size=500)
    draw_snowflake(order=level, size=500)


if __name__ == "__main__":
    main()