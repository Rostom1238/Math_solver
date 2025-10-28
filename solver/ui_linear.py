from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QCheckBox, QSizePolicy
)
from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtCore import Qt
from core_linear import solve_linear_core, clean
class LinearSolver(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fonction affine")
        self.resize(1000, 600)
        self.setStyleSheet(open("dark_theme.qss", encoding="utf-8").read())
        self.setup_ui()

    def setup_ui(self):

        self.title = QLabel("Résolution d'Équation Linéaire")
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)

        self.input_a = QLineEdit()
        self.input_b = QLineEdit()

        input_layout = QVBoxLayout()
        for label_text, field in [("a :", self.input_a), ("b :", self.input_b)]:
            row = QHBoxLayout()
            row.setSpacing(4)

            lbl = QLabel(label_text)
            lbl.setObjectName("abcLabel")
            lbl.setAlignment(Qt.AlignCenter)

            row.addWidget(lbl)
            row.addWidget(field)
            row.addStretch()  # ← pousse tout à gauche
    
            input_layout.addLayout(row)

        self.learn_mode = QCheckBox("🧠 Mode apprentissage")
        self.learn_mode.setFont(QFont("Arial", 11))
        self.learn_mode.setChecked(False)
        
        self.solve_button = QPushButton("Résoudre")
        self.solve_button.clicked.connect(self.solve)
        
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.solve_button)

        # Result
        self.result_label = QLabel("")
        self.result_label.setObjectName("resultLabel")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        # Layout principal
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title)
        main_layout.addSpacing(10)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.learn_mode)
        main_layout.addSpacing(15)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.result_label)
        main_layout.addStretch(2)
        self.setLayout(main_layout)
    def explain_linear(self, a, b):
        if a == 0:
            if b == 0:
                return "♾️ L'équation est vraie pour tout x (infinité de solutions)."
            else:
                return "❌ Pas de solution (équation impossible)."
        x = -b / a
        explanation = (
            "<b>1. Équation :</b> ax + b = 0<br>"
            f"<b>2. Isolation de x :</b> x = -b/a = -({b})/({a}) = {clean(x)}<br>"
        )
        return explanation

    def solve(self):
        try:
            a = float(self.input_a.text())
            b = float(self.input_b.text())
            result = solve_linear_core(a, b)
            x = result['x']
            if self.learn_mode.isChecked():
                expl = self.explain_linear(a, b)
                QMessageBox.information(self, "🧠 Explication", expl)
            if a == 0 and b != 0:
                self.result_label.setText("❌ Il n'y a pas de solution.")
            elif a == 0 and b == 0:
                self.result_label.setText("♾️ Il y a une infinité de solutions.")
            else:
                self.result_label.setText(f"✅ Un unique résultat : x = {x}")

        except ValueError:
            QMessageBox.warning(self, "Erreur", "Entrée invalide. Utilise des nombres.")

