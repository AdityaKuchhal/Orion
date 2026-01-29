import calendar
from datetime import date
from typing import Tuple

from invera.domain.models import FiscalYearRange


def extract_corp_token(corp_name: str) -> str:
    tokens = corp_name.strip().split()
    if not tokens:
        raise ValueError("Corporation name cannot be empty")
    return tokens[-1]


def compute_subtotal_and_tax(total_inclusive: float, rate: float = 0.13) -> Tuple[float, float]:
    subtotal = round(total_inclusive / (1 + rate), 2)
    tax = round(total_inclusive - subtotal, 2)
    return subtotal, tax


def invoice_number_for_month(corp_token: str, year: int, month: int) -> str:
    yy = year % 100
    mm = month
    return f"{corp_token}-{yy:02d}{mm:02d}"


def months_in_fiscal_year(fy: FiscalYearRange) -> list[tuple[int, int]]:
    out: list[Tuple[int, int]] = []
    y, m = fy.start_year, fy.start_month
    end_y, end_m = fy.end_year, fy.end_month
    while (y, m) <= (end_y, end_m):
        out.append((y, m))
        m += 1
        if m > 12:
            m = 1
            y += 1
    return out


def format_memo(template: str, year: int, month: int) -> str:
    month_name = calendar.month_name[month]
    return template.replace("{Month}", month_name).replace("{Year}", str(year))


def invoice_date_for_month(year: int, month: int) -> date:
    return date(year, month, 1)
