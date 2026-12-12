from copy import copy
from openpyxl.styles import PatternFill

from config import GREEN_FILL, YELLOW_FILL

GREEN = PatternFill(
    start_color=GREEN_FILL,
    end_color=GREEN_FILL,
    fill_type="solid"
)

YELLOW = PatternFill(
    start_color=YELLOW_FILL,
    end_color=YELLOW_FILL,
    fill_type="solid"
)


def copy_style(src_cell, dst_cell):
    """
    Полное копирование стиля ячейки.
    """

    if src_cell.has_style:

        dst_cell.font = copy(src_cell.font)
        dst_cell.border = copy(src_cell.border)
        dst_cell.fill = copy(src_cell.fill)
        dst_cell.number_format = copy(src_cell.number_format)
        dst_cell.protection = copy(src_cell.protection)
        dst_cell.alignment = copy(src_cell.alignment)


def adjust_row_height(ws, row):
    """
    Примерная регулировка высоты строки.
    """

    h_text = str(ws.cell(row=row, column=8).value or "")
    i_text = str(ws.cell(row=row, column=9).value or "")

    total = len(h_text) + len(i_text)

    if total < 120:
        ws.row_dimensions[row].height = 80
    elif total < 250:
        ws.row_dimensions[row].height = 110
    else:
        ws.row_dimensions[row].height = 140
