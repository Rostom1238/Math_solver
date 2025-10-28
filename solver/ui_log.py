import numpy as np
import sys
import matplotlib
matplotlib.use('Qt5Agg') 
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QCheckBox, QDialog, QSizePolicy
)
from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtCore import Qt
from shared_functions import clean

class LogarithmicSolver(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Résolution logarithmique")
        self.resize(1000, 600)
        self.setStyleSheet(open("dark_theme.qss", encoding="utf-8").read())
        self.setup_ui()
    def setup_ui(self):
        self.title = QLabel("Résolution d'Equation Logarithmique")
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)

        self.input_equation = QLineEdit()
        input_layout = QVBoxLayout()
        row = QHBoxLayout()
        row.addWidget(self.input_equation)
        row.addStretch()

        input_layout.setAlignment(Qt.AlignCenter)
        input_layout.addLayout(row)

        self.learn_mode = QCheckBox("🧠 Mode Apprentissage")
        self.learn_mode.setChecked(False)
        
        self.solve_button = QPushButton("Résoudre")
        self.solve_button.clicked.connect(self.solve)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.solve_button)

        self.result_label = QLabel("")
        self.result_label.setObjectName("resultLabel")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.tips_label = QLabel("")
        self.tips_label.setObjectName("tips")
        self.tips_label.setWordWrap(True)
        self.tips_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.tips_label.hide()

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title)
        main_layout.addSpacing(10)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.learn_mode)
        main_layout.addSpacing(15)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.result_label)
        main_layout.addWidget(self.tips_label)
        self.setLayout(main_layout)
    def solve(self):
        equation = self.input_equation.text() 
        try:
            if "=" not in equation:
                self.result_label.setText("❌ Format invalide. Ex: log(x) = 2")

            left, right = map(str.strip, equation.split("="))
            right = float(right)

            if left == "log(x)":
                self.result_label.setText(f"x = {clean(10 ** right)}")
                if self.learn_mode.isChecked():
                    self.tips_label.setText("""L'expression log(x) représente le logarithme décimal de x, c’est-à-dire le logarithme en base 10.
                                               Cela signifie :
                                               log(x) = le nombre auquel il faut élever 10 pour obtenir x.
                                               ✅ Exemple :
                                                  log(100) = 2, car 10² = 100
                                                  log(1000) = 3, car 10³ = 1000
                                               ⚠️ Conditions :
                                                  x doit être strictement positif (x > 0)
                                                  Le logarithme n’est pas défini pour 0 ou un nombre négatif
""")
                    self.tips_label.show()
            if left.startswith("log_"):
                self.handle_log_base(left, right)
                if self.learn_mode.isChecked():
                    self.tips_label.setText("log_a(x) est le logarithme de x en base a."
                                            "Cela signifie : log_a(x) = b  ⇔  a^b = x"
                                            "Donc ici : x = a^" + str(right)
)
                    self.tips_label.show()
                else:
                    self.tips_label.hide()
            if left.startswith("log(") and left.endswith(")"):
                inside = left[4:-1].strip()
                self.result_label.setText(f"{inside} = {clean(10 ** right)}")
                if self.learn_mode.isChecked():
                    self.tips_label.setText(f"""Cette expression représente le logarithme décimal de {inside}, c’est-à-dire en base 10.
                                            On cherche le nombre auquel il faut élever 10 pour obtenir {inside}.
                                            Donc : {inside} = 10^{right}
""")
                    self.tips_label.show()
                else:
                    self.tips_label.hide()
            if left.startswith("ln(") or left.startswith("log_e"):
                if left.endswith(")"):
                    inside = left[left.find("(")+1:-1].strip()
                    self.result_label.setText(f"{inside} = {clean(math.e ** right)}")
                    if self.learn_mode.isChecked():
                        self.tips_label.setText("ln(x) est le logarithme népérien de x, c’est-à-dire en base e.(log_e)/n"
                                                "Cela signifie : ln(x) = a  ⇔  e^a = x"
                                                "Donc ici : x = e^" + str(right)
)
                        self.tips_label.show()
                    else:
                        self.tips_label.hide()
        except ValueError:
            QMessageBox.warning(self, "Erreur", "❌ Entrée invalide.")
    def handle_log_base(self, left: str, right: float):
        """Gère le cas log_b(x) = a → x = b^a"""
        try:
            content = left[4:]  
            if "(" not in content or not content.endswith(")"):
                 QMessageBox.warning(self, "Erreur", "❌ Mauvais format. Exemple : log_2(x)")

            base_str, inside = content.split("(", 1)
            base = float(base_str.strip())
            inside = inside[:-1].strip()

            if inside != "x":
                 QMessageBox.warning(self, "Erreur", "❌ Résolution limitée à log_b(x) pour l’instant.")

            return self.result_label.setText(f"x = {clean(base ** right)}")

        except Exception:
             QMessageBox.warning(self, "Erreur", "❌ Format log_b(x) invalide.")
