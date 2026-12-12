from transfer import transfer_daily_to_monthly

from config import (
    DAILY_DIR,
    MONTHLY_DIR,
    OUTPUT_DIR,
)


# === НАСТРОЙКИ ===
DAILY_FILE = DAILY_DIR / "Общая сводка11.xlsx"
MONTHLY_FILE = MONTHLY_DIR / "Сводка_май-июнь_2026.xlsx"

OUTPUT_FILE = OUTPUT_DIR / "Сводка_май-июнь_2026_updated_11.xlsx"

DATE_STR = "11.05.26"


# === ПРОВЕРКИ ===
if not DAILY_FILE.exists():
    raise FileNotFoundError(
        f"Не найден файл: {DAILY_FILE}"
    )

if not MONTHLY_FILE.exists():
    raise FileNotFoundError(
        f"Не найден файл: {MONTHLY_FILE}"
    )


# === ЗАПУСК ===
transfer_daily_to_monthly(
    daily_file=DAILY_FILE,
    monthly_file=MONTHLY_FILE,
    output_file=OUTPUT_FILE,
    date_str=DATE_STR,
)
