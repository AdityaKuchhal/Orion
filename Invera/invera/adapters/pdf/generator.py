from datetime import date
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from invera import config


def _currency(amount: float) -> str:
    return f"${amount:,.2f}"


def _date_str(d: date) -> str:
    return d.strftime("%m/%d/%Y")


_env = Environment(
    loader=FileSystemLoader(str(config.PROJECT_ROOT / "templates")),
    autoescape=select_autoescape(["html", "xml"]),
)


def generate_invoice_pdf(
    output_path: Path,
    *,
    invoice_number: str,
    invoice_date: date,
    corp_name: str,
    corp_address_line_1: str,
    corp_address_line_2: str,
    description: str,
    subtotal: float,
    tax: float,
    total: float,
    balance_due: float,
    generated_at: str,
) -> None:
    try:
        from weasyprint import CSS, HTML
    except Exception as e:
        raise RuntimeError(
            "WeasyPrint failed to load native dependencies (Pango/Cairo/GLib).\n\n"
            "On macOS (Homebrew):\n"
            "  brew install pango glib cairo gdk-pixbuf libffi\n"
            "  export DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/local/lib\n\n"
            "On Windows, install the GTK/Pango runtime required by WeasyPrint.\n\n"
            f"Original error: {e}"
        ) from e

    template = _env.get_template("invoice.html")
    css_path = config.PROJECT_ROOT / "styles" / "invoice.css"

    logo_src = None
    try:
        if config.LOGO_PATH.exists():
            logo_src = str(config.LOGO_PATH.relative_to(config.PROJECT_ROOT)).replace("\\", "/")
    except Exception:
        if config.LOGO_PATH.exists():
            logo_src = str(config.LOGO_PATH)

    html = template.render(
        sender={
            "name": config.SENDER_NAME,
            "address_line_1": config.SENDER_ADDRESS_LINE_1,
            "address_line_2": config.SENDER_ADDRESS_LINE_2,
        },
        invoice={
            "invoice_number": invoice_number,
            "invoice_date": _date_str(invoice_date),
        },
        bill_to={
            "name": corp_name,
            "address_line_1": corp_address_line_1,
            "address_line_2": corp_address_line_2,
        },
        line_item={
            "description": description,
            "amount": _currency(subtotal),
        },
        totals={
            "subtotal": _currency(subtotal),
            "tax": _currency(tax),
            "total": _currency(total),
            "payments_credits": _currency(0.0),
            "balance_due": _currency(balance_due),
        },
        footer={
            "gst_hst_number": config.GST_HST_NUMBER,
            "generated_at": generated_at,
            "logo_src": logo_src,
        },
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=html, base_url=str(config.PROJECT_ROOT)).write_pdf(
        str(output_path),
        stylesheets=[CSS(filename=str(css_path))],
    )
