import datetime

DIGITS = {
    "0": [
        " *** ",
        "*   *",
        "*   *",
        "*   *",
        " *** "
    ],
    "1": [
        "  *  ",
        " **  ",
        "  *  ",
        "  *  ",
        " *** "
    ],
    "2": [
        " *** ",
        "*   *",
        "  ** ",
        " *   ",
        "*****"
    ],
    "3": [
        " *** ",
        "*   *",
        "  ** ",
        "*   *",
        " *** "
    ],
    "4": [
        "*   *",
        "*   *",
        "*****",
        "    *",
        "    *"
    ],
    "5": [
        "*****",
        "*    ",
        "**** ",
        "    *",
        "**** "
    ],
    "6": [
        " *** ",
        "*    ",
        "**** ",
        "*   *",
        " *** "
    ],
    "7": [
        "*****",
        "    *",
        "   * ",
        "  *  ",
        "  *  "
    ],
    "8": [
        " *** ",
        "*   *",
        " *** ",
        "*   *",
        " *** "
    ],
    "9": [
        " *** ",
        "*   *",
        " ****",
        "    *",
        " *** "
    ]
}


def get_birth_date():
    day = int(input("Введите день рождения: "))
    month = int(input("Введите месяц рождения: "))
    year = int(input("Введите год рождения: "))
    return day, month, year


def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def get_weekday(day, month, year):
    dt = datetime.date(year, month, day)
    weekdays = [
        "понедельник", "вторник", "среда",
        "четверг", "пятница", "суббота", "воскресенье"
    ]
    return weekdays[dt.weekday()]


def get_age(day, month, year):
    today = datetime.date.today()
    age = today.year - year
    if (today.month, today.day) < (month, day):
        age -= 1
    return age


def render_digit(ch):
    return DIGITS[ch]


def display_date(day, month, year):
    date_str = f"{day:02d} {month:02d} {year}"
    tokens = date_str.split(" ")

    lines = [""] * 5
    for i, token in enumerate(tokens):
        digit_lines = []
        for ch in token:
            digit_lines.append(render_digit(ch))

        for row in range(5):
            parts = [digit_lines[d][row] for d in range(len(digit_lines))]
            lines[row] += " ".join(parts)

        if i < len(tokens) - 1:
            for row in range(5):
                lines[row] += "     "

    for line in lines:
        print(line)


def main():
    day, month, year = get_birth_date()

    leap = is_leap_year(year)
    weekday = get_weekday(day, month, year)
    age = get_age(day, month, year)

    print()
    print(f"Високосный год: {'да' if leap else 'нет'}")
    print(f"День недели: {weekday}")
    print(f"Возраст: {age} лет")
    print()
    display_date(day, month, year)


if __name__ == "__main__":
    main()
