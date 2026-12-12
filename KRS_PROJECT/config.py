from pathlib import Path

# === ОСНОВНЫЕ ПАПКИ ===
BASE_DIR = Path(__file__).resolve().parent

INPUT_DIR = BASE_DIR / "input"
DAILY_DIR = INPUT_DIR / "daily"
MONTHLY_DIR = INPUT_DIR / "monthly"
MOVEMENT_DIR = INPUT_DIR / "movement"

OUTPUT_DIR = BASE_DIR / "output"
ARCHIVE_DIR = BASE_DIR / "archive"
LOGS_DIR = BASE_DIR / "logs"

# === ЦЕХА ===
ALLOWED_WORKSHOPS = [
    "ЦКРС-1",
    "ЦКРС-2",
    "ЦКРС-7"
]

# === ЦВЕТА ===
GREEN_FILL = "FF00B050"
YELLOW_FILL = "FFFFFF00"
