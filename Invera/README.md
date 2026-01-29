# Invera

Monthly PDF invoice generator for property management. Python-based Windows desktop MVP.

## Setup

```bash
pip install -r requirements.txt
```

Requires **Python 3.9+**, **WeasyPrint** (HTML/CSS → PDF), **Jinja2** (templating), and **PyQt6** (desktop UI, dark mode).

## Run

```bash
python main.py
```

Or on some setups:

```bash
py main.py
```

## Usage

1. Fill in **Corporation Name / Number** (e.g. `YRCC 961`, `TSCC 1704`). The last token becomes the Corp Token and folder name.
2. **Address Line 1** and **Address Line 2**.
3. **Fiscal Year** as `MM/YYYY - MM/YYYY` (e.g. `04/2025 - 09/2025`). One invoice per month in that range.
4. **Memo** with `{Month}` and `{Year}` placeholders (e.g. `Management Fees - {Month} {Year}`).
5. **Total Invoice Amount** inclusive of 13% HST. Subtotal and tax are computed.
6. Choose **Output folder**. PDFs are written under `<output_folder>/<CorpToken>/<invoice_number>.pdf` (e.g. `961/961-2510.pdf`).

Click **Generate PDFs** to create one PDF per month. Same inputs can be run again (no locking).

## Project layout

- `invera/` — package
  - `config.py` — sender, GST/HST No., logo path, HST rate (hardcoded for MVP)
  - `domain/` — models, invoice rules, corp token, tax, validation
  - `use_cases/` — generate-invoices orchestration
  - `adapters/pdf/` — WeasyPrint (HTML/CSS) PDF generator
  - `adapters/ui/` — PyQt6 dashboard (dark mode)
- `assets/logo.png` — logo on every invoice
- `main.py` — entry point

## Invoice rules

- **Invoice #:** `<CorpToken>-<YYMM>` (e.g. `961-2510`).
- **Date:** 1st of the invoice month, `MM/DD/YYYY`.
- **Tax:** 13% HST only. User enters total; subtotal = Total ÷ 1.13, tax = Total − subtotal.
- **Logo** and **GST/HST No.** are the same on every invoice (from config/assets).
