from openpyxl import load_workbook

from config import ALLOWED_WORKSHOPS
from utils import (
    normalize_well,
    is_zr,
    is_zr_not_finished,
)

from formatting import (
    copy_style,
    adjust_row_height,
    GREEN,
    YELLOW,
)


def find_last_data_row(ws):
    """
    Поиск последней заполненной строки.
    """

    for row in range(ws.max_row, 1, -1):

        if ws.cell(row=row, column=1).value:
            return row

    return 1


def find_sheet(wb, workshop, brigade):
    """
    Ищет лист бригады.

    Поддерживает:
    Ц-2 бр19
    Ц-2 бр19 (х)
    """

    workshop_short = workshop.replace("ЦКРС-", "Ц-")

    target = f"{workshop_short} бр{brigade}"

    for sheet in wb.sheetnames:

        if sheet.startswith(target):
            return sheet

    return None


def transfer_daily_to_monthly(
    daily_file,
    monthly_file,
    output_file,
    date_str,
):

    wb_daily = load_workbook(daily_file)
    ws_daily = wb_daily.active

    wb_target = load_workbook(monthly_file)

    for row in ws_daily.iter_rows(min_row=2):

        workshop = row[1].value
        brigade = row[2].value

        # === ФИЛЬТР ЦЕХОВ ===
        if workshop not in ALLOWED_WORKSHOPS:
            continue

        if not workshop or not brigade:
            continue

        # === ПОИСК ЛИСТА ===
        sheet_name = find_sheet(
            wb_target,
            workshop,
            brigade,
        )

        if not sheet_name:
            print(f"⚠ Не найден лист: {workshop} бр{brigade}")
            continue

        ws = wb_target[sheet_name]

        last_row = find_last_data_row(ws)
        new_row = last_row + 1

        # === ДАТА ===
        ws.cell(row=new_row, column=1).value = date_str

        # === СТИЛИ ===
        for col in range(1, 12):
            copy_style(
                ws.cell(row=last_row, column=col),
                ws.cell(row=new_row, column=col),
            )

        # === ПРОВЕРКА СКВАЖИНЫ ===
        prev_well = normalize_well(
            ws.cell(row=last_row, column=5).value,
        )

        current_well = normalize_well(
            row[4].value,
        )

        same_well = prev_well == current_well

        # === B-F ===
        if same_well:

            # копируем из прошлого дня
            for col in range(2, 7):
                ws.cell(
                    row=new_row,
                    column=col,
                ).value = ws.cell(
                    row=last_row,
                    column=col,
                ).value

            # G тоже копируем
            ws.cell(row=new_row, column=7).value = ws.cell(row=last_row, column=7).value

        else:

            print(
                f"🚛 Новая скважина: "
                f"{sheet_name}"
            )

            # B-E
            for col in range(2, 6):
                ws.cell(
                    row=new_row,
                    column=col,
                ).value = row[col - 1].value

            # F
            ws.cell(row=new_row, column=6).value = ""

            # G
            ws.cell(row=new_row, column=7).value = row[6].value

        # === H-I ===
        h_val = row[7].value
        i_val = row[8].value

        ws.cell(row=new_row, column=8).value = h_val
        ws.cell(row=new_row, column=9).value = i_val

        # === J-K ===
        ws.cell(row=new_row, column=10).value = row[9].value
        ws.cell(row=new_row, column=11).value = row[10].value

        # === ЗАЛИВКИ ===
        combined = f"{h_val} {i_val}"

        if is_zr_not_finished(combined):

            for col in range(2, 6):
                ws.cell(
                    row=new_row,
                    column=col,
                ).fill = YELLOW

        elif is_zr(combined):

            for col in range(2, 6):
                ws.cell(
                    row=new_row,
                    column=col,
                ).fill = GREEN

        # === ВЫСОТА ===
        adjust_row_height(ws, new_row)

    wb_target.save(output_file)

    print("✅ Готово")
