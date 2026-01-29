from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from invera.config import PROJECT_ROOT
from invera.domain.validation import build_invoice_input
from invera.use_cases.generate_invoices import generate_invoices

DARK_STYLESHEET = """
    QMainWindow, QWidget {
        background-color: #1e1e2e;
    }
    QLabel {
        color: #cdd6f4;
        font-size: 13px;
    }
    QLineEdit {
        background-color: #313244;
        color: #cdd6f4;
        border: 1px solid #45475a;
        border-radius: 6px;
        padding: 8px 10px;
        font-size: 13px;
        selection-background-color: #45475a;
    }
    QLineEdit:focus {
        border-color: #89b4fa;
    }
    QLineEdit::placeholder {
        color: #6c7086;
    }
    QPushButton {
        background-color: #45475a;
        color: #cdd6f4;
        border: none;
        border-radius: 6px;
        padding: 10px 18px;
        font-size: 13px;
    }
    QPushButton:hover {
        background-color: #585b70;
    }
    QPushButton:pressed {
        background-color: #313244;
    }
    QPushButton#generateBtn {
        background-color: #89b4fa;
        color: #1e1e2e;
        font-weight: bold;
        padding: 12px 24px;
    }
    QPushButton#generateBtn:hover {
        background-color: #b4befe;
    }
    QPushButton#generateBtn:pressed {
        background-color: #74c7ec;
    }
    QScrollArea {
        border: none;
        background-color: transparent;
    }
"""


class DashboardWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Invera — Invoice Generator")
        self.setMinimumSize(520, 560)
        self.resize(580, 640)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setSpacing(16)
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("New invoice run")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #cdd6f4;")
        layout.addWidget(title)

        form = QWidget()
        form_layout = QFormLayout(form)
        form_layout.setSpacing(12)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        self.corp = QLineEdit()
        self.corp.setPlaceholderText("e.g. YRCC 961, TSCC 1704")
        form_layout.addRow("Corporation Name / Number", self.corp)

        self.addr1 = QLineEdit()
        self.addr1.setPlaceholderText("Street address")
        form_layout.addRow("Address Line 1", self.addr1)

        self.addr2 = QLineEdit()
        self.addr2.setPlaceholderText("City, Province, Postal")
        form_layout.addRow("Address Line 2", self.addr2)

        self.fy = QLineEdit()
        self.fy.setPlaceholderText("e.g. 04/2025 - 09/2025")
        form_layout.addRow("Fiscal Year", self.fy)

        self.memo = QLineEdit()
        self.memo.setPlaceholderText("Management Fees - July 2001")
        self.memo.setText("Management Fees - {Month} {Year}")
        form_layout.addRow("Memo", self.memo)

        self.total = QLineEdit()
        self.total.setPlaceholderText("e.g. 2079.58")
        form_layout.addRow("Total Invoice Amount", self.total)

        out_row = QWidget()
        out_layout = QHBoxLayout(out_row)
        out_layout.setContentsMargins(0, 0, 0, 0)
        out_layout.setSpacing(8)
        self.out_dir = QLineEdit()
        self.out_dir.setPlaceholderText("Folder for PDFs")
        self.out_dir.setText(str(PROJECT_ROOT / "output"))
        browse = QPushButton("Browse…")
        browse.clicked.connect(self._on_browse)
        out_layout.addWidget(self.out_dir, 1)
        out_layout.addWidget(browse)
        form_layout.addRow("Output folder", out_row)

        scroll = QScrollArea()
        scroll.setWidget(form)
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        layout.addWidget(scroll, 1)

        self.generate_btn = QPushButton("Generate PDFs")
        self.generate_btn.setObjectName("generateBtn")
        self.generate_btn.clicked.connect(self._on_generate)
        layout.addWidget(self.generate_btn)

    def _on_browse(self) -> None:
        start = self.out_dir.text().strip() or str(PROJECT_ROOT)
        path = QFileDialog.getExistingDirectory(
            self,
            "Choose output folder",
            start,
        )
        if path:
            self.out_dir.setText(path)

    def _on_generate(self) -> None:
        try:
            inp = build_invoice_input(
                corp_name=self.corp.text().strip(),
                corp_address_line_1=self.addr1.text().strip(),
                corp_address_line_2=self.addr2.text().strip(),
                fiscal_year_str=self.fy.text().strip(),
                memo_template=self.memo.text().strip(),
                total_inclusive_str=self.total.text().strip(),
            )
        except ValueError as ex:
            QMessageBox.critical(self, "Validation error", str(ex))
            return

        base_str = self.out_dir.text().strip()
        if not base_str:
            QMessageBox.warning(self, "Output folder", "Please choose an output folder.")
            return
        base_dir = Path(base_str)
        try:
            paths = generate_invoices(inp, base_dir)
        except Exception as ex:
            QMessageBox.critical(self, "Error", f"Failed to generate PDFs:\n{ex}")
            return

        QMessageBox.information(
            self,
            "Done",
            f"Generated {len(paths)} invoice(s) in:\n{base_dir}",
        )


def run_dashboard() -> None:
    app = QApplication([])
    app.setStyle("Fusion")
    app.setStyleSheet(DARK_STYLESHEET)
    w = DashboardWindow()
    w.show()
    app.exec()
