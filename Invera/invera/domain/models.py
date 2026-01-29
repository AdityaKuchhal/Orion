from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class FiscalYearRange:
    start_month: int
    start_year: int
    end_month: int
    end_year: int

    def __post_init__(self) -> None:
        if not (1 <= self.start_month <= 12 and 1 <= self.end_month <= 12):
            raise ValueError("Month must be 1–12")
        start = self.start_year * 12 + self.start_month
        end = self.end_year * 12 + self.end_month
        if start > end:
            raise ValueError("Fiscal year start must be before or equal to end")


@dataclass(frozen=True)
class InvoiceInput:
    corp_name: str
    corp_address_line_1: str
    corp_address_line_2: str
    fiscal_year: FiscalYearRange
    memo_template: str
    total_inclusive: float

    def __post_init__(self) -> None:
        if self.total_inclusive <= 0:
            raise ValueError("Total (inclusive of tax) must be positive")
