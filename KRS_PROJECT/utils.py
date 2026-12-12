import re
from datetime import datetime


def normalize_well(text):
    """
    Нормализует название скважины.
    Нужно для сравнения:
    одна и та же скважина или новая.
    """

    if not text:
        return ""

    t = str(text).lower()

    # убираем пробелы
    t = t.replace(" ", "")

    # унифицируем d=146
    t = t.replace("d=", "d")

    return t


def split_main_text(text):
    """
    Отделяет основной текст
    от блока "Планируемые работы".
    """

    if not text:
        return ""

    return str(text).split("Планируемые работы")[0]


def is_zr(text):
    """
    Проверка:
    является ли запись З/Р КРС.
    """

    t = split_main_text(text).lower()

    variants = [
        "з/р крс",
        "зр крс",
        "з/р,переезд",
        "з/р, переезд"
    ]

    return any(v in t for v in variants)


def is_zr_not_finished(text):
    """
    З/Р, но ремонт не закончен.
    """

    t = split_main_text(text).lower()

    return (
        "з/р" in t
        and "не закончен" in t
    )


def extract_current_depth(text):
    """
    Ищет текущий забой:
    т2484
    """

    if not text:
        return None

    text = str(text).lower()

    match = re.search(r"т\s*(\d+(?:\.\d+)?)", text)

    if match:
        return float(match.group(1))

    return None


def parse_date(date_text):
    """
    Преобразует дату Excel в datetime.
    """

    if not date_text:
        return None

    formats = [
        "%d.%m.%y",
        "%d.%m.%Y",
        "%d.%m"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(str(date_text), fmt)
        except ValueError:
            pass

    return None
