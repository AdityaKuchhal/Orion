from datetime import datetime
from pathlib import Path

from invera.config import HST_RATE
from invera.domain.models import InvoiceInput
from invera.domain.invoice import (
    extract_corp_token,
    compute_subtotal_and_tax,
    invoice_number_for_month,
    months_in_fiscal_year,
    format_memo,
    invoice_date_for_month,
)
from invera.adapters.pdf.generator import generate_invoice_pdf


def generate_invoices(input_data: InvoiceInput, base_output_dir: Path) -> list[Path]:
    corp_token = extract_corp_token(input_data.corp_name)
    subtotal, tax = compute_subtotal_and_tax(input_data.total_inclusive, HST_RATE)
    total = input_data.total_inclusive
    balance_due = total
    generated_at = datetime.now().strftime("%b %d, %Y (%I:%M %p)")

    corp_folder = base_output_dir / corp_token
    corp_folder.mkdir(parents=True, exist_ok=True)

    created: list[Path] = []
    for year, month in months_in_fiscal_year(input_data.fiscal_year):
        inv_num = invoice_number_for_month(corp_token, year, month)
        inv_date = invoice_date_for_month(year, month)
        description = format_memo(input_data.memo_template, year, month)

        out_path = corp_folder / f"{inv_num}.pdf"
        generate_invoice_pdf(
            out_path,
            invoice_number=inv_num,
            invoice_date=inv_date,
            corp_name=input_data.corp_name,
            corp_address_line_1=input_data.corp_address_line_1,
            corp_address_line_2=input_data.corp_address_line_2,
            description=description,
            subtotal=subtotal,
            tax=tax,
            total=total,
            balance_due=balance_due,
            generated_at=generated_at,
        )
        created.append(out_path)

    return created
