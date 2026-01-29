from invera.domain.models import FiscalYearRange, InvoiceInput


def parse_fiscal_year(s: str) -> FiscalYearRange:
    s = s.strip()
    if "-" not in s:
        raise ValueError("Fiscal year must be in form: MM/YYYY - MM/YYYY")
    parts = s.split("-", 1)
    start_s = parts[0].strip()
    end_s = parts[1].strip()
    try:
        start_m, start_y = _parse_mm_yyyy(start_s)
        end_m, end_y = _parse_mm_yyyy(end_s)
    except ValueError as e:
        raise ValueError("Fiscal year: use MM/YYYY for start and end (e.g. 04/2025 - 09/2025)") from e
    return FiscalYearRange(
        start_month=start_m,
        start_year=start_y,
        end_month=end_m,
        end_year=end_y,
    )


def _parse_mm_yyyy(s: str) -> tuple[int, int]:
    s = s.strip()
    if "/" not in s:
        raise ValueError(f"Expected MM/YYYY, got {s!r}")
    m_str, y_str = s.split("/", 1)
    m = int(m_str.strip())
    y = int(y_str.strip())
    if not (1 <= m <= 12):
        raise ValueError(f"Month must be 1–12, got {m}")
    if y < 1900 or y > 2100:
        raise ValueError(f"Year out of range: {y}")
    return m, y


def parse_total_inclusive(s: str) -> float:
    s = s.strip().replace(",", "").replace("$", "")
    if not s:
        raise ValueError("Total amount is required")
    try:
        value = float(s)
    except ValueError:
        raise ValueError("Total amount must be a number") from None
    if value <= 0:
        raise ValueError("Total amount must be positive")
    return round(value, 2)


def build_invoice_input(
    corp_name: str,
    corp_address_line_1: str,
    corp_address_line_2: str,
    fiscal_year_str: str,
    memo_template: str,
    total_inclusive_str: str,
) -> InvoiceInput:
    corp_name = corp_name.strip()
    if not corp_name:
        raise ValueError("Corporation name is required")

    addr1 = corp_address_line_1.strip()
    addr2 = corp_address_line_2.strip()
    if not addr1:
        raise ValueError("Address Line 1 is required")

    memo = memo_template.strip()
    if not memo:
        raise ValueError("Memo is required")

    fy = parse_fiscal_year(fiscal_year_str)
    total = parse_total_inclusive(total_inclusive_str)

    return InvoiceInput(
        corp_name=corp_name,
        corp_address_line_1=addr1,
        corp_address_line_2=addr2,
        fiscal_year=fy,
        memo_template=memo,
        total_inclusive=total,
    )
