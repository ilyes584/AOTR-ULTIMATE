
import sys
import json
import os
from pathlib import Path

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QLabel, QPushButton, QTabWidget, QLineEdit,
    QMessageBox
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt

# DOSSIER DE SAUVEGARDE WINDOWS CORRIGE
DATA_DIR = Path(os.environ["LOCALAPPDATA"]) / "AOTR-ULTIMATE"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_FILE = DATA_DIR / "items.json"


def load_items():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []


def save_items(items):
    DATA_FILE.write_text(
        json.dumps(items, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


class AOTRApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AOTR ULTIMATE")
        self.resize(1050, 700)
        self.items = load_items()

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #111111;
                color: white;
            }
            QLabel { color: white; }
            QPushButton {
                background-color: #9e1515;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover { background-color: #c52222; }
            QLineEdit {
                background-color: #242424;
                color: white;
                border: 1px solid #555;
                padding: 8px;
            }
            QTabWidget::pane { border: 1px solid #444; }
            QTabBar::tab {
                background: #222;
                color: white;
                padding: 12px;
            }
            QTabBar::tab:selected { background: #9e1515; }
        """)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.add_home()
        self.add_reference_tabs()
        self.add_trade_tab()

    def add_home(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("AOTR ULTIMATE")
        title.setFont(QFont("Arial", 28, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Compagnon Attack on Titan Revolution")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(QLabel("Bienvenue dans AOTR ULTIMATE !"))
        layout.addStretch()

        self.tabs.addTab(page, "Accueil")

    def add_reference_tabs(self):
        for section in [
            "Équipement", "Inventaire", "Titans",
            "Compétences", "Perks", "Familles", "Cosmétiques"
        ]:
            page = QWidget()
            layout = QVBoxLayout(page)
            layout.addWidget(QLabel(section))
            layout.addWidget(QLabel(
                f"Informations sur {section}."
            ))
            self.tabs.addTab(page, section)

    def add_trade_tab(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("CALCULATEUR DE TRADE")
        title.setFont(QFont("Arial", 20, QFont.Weight.Bold))

        self.give_name = QLineEdit()
        self.give_name.setPlaceholderText("Objet que tu donnes")

        self.give_value = QLineEdit()
        self.give_value.setPlaceholderText("Valeur estimée")

        self.receive_name = QLineEdit()
        self.receive_name.setPlaceholderText("Objet que tu reçois")

        self.receive_value = QLineEdit()
        self.receive_value.setPlaceholderText("Valeur estimée")

        calculate = QPushButton("CALCULER LE TRADE")
        calculate.clicked.connect(self.calculate_trade)

        self.result = QLabel("Résultat : en attente")
        self.result.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(QLabel("TU DONNES"))
        layout.addWidget(self.give_name)
        layout.addWidget(self.give_value)
        layout.addWidget(QLabel("TU REÇOIS"))
        layout.addWidget(self.receive_name)
        layout.addWidget(self.receive_value)
        layout.addWidget(calculate)
        layout.addWidget(self.result)

        self.tabs.addTab(page, "Trade")

    def calculate_trade(self):
        try:
            give = float(self.give_value.text().replace(",", "."))
            receive = float(self.receive_value.text().replace(",", "."))
        except ValueError:
            QMessageBox.warning(
                self, "Erreur", "Entre des valeurs numériques valides."
            )
            return

        difference = receive - give

        if difference > 0:
            verdict = "Tu gagnes selon les valeurs estimées !"
        elif difference < 0:
            verdict = "Tu perds selon les valeurs estimées."
        else:
            verdict = "Trade équilibré !"

        self.result.setText(
            f"{verdict}\nDifférence : {difference:+.2f}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AOTRApp()
    window.show()
    sys.exit(app.exec())
