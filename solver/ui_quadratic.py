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
from core_quadratic import solve_quadratic_core, show_graph
from shared_functions import clean
import asyncio

class QuadraticSolver(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Résolution Quadratique")
        self.resize(1000, 600)
        self.setStyleSheet(open("dark_theme.qss", encoding="utf-8").read())
        self.setup_ui()


    def setup_ui(self):
        self.title = QLabel("Résolution d'Équation Quadratique")
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)

        self.input_a = QLineEdit()
        self.input_b = QLineEdit()
        self.input_c = QLineEdit()

        input_layout = QVBoxLayout()
        for label_text, field in [("a :", self.input_a), ("b :", self.input_b), ("c :", self.input_c)]:
            row = QHBoxLayout()
            row.setSpacing(4)
            
            lbl = QLabel(label_text)
            lbl.setObjectName("abcLabel")

            row.addWidget(lbl)
            row.addWidget(field)
            row.addStretch()  # ← pousse tout à gauche
            
            input_layout.setAlignment(Qt.AlignCenter)
            input_layout.addLayout(row)

        self.learn_mode = QCheckBox("🧠 Mode Apprentissage")
        self.learn_mode.setChecked(False)

        self.solve_button = QPushButton("Résoudre")
        self.graph_button = QPushButton("Afficher le graphe")
        self.solve_button.clicked.connect(self.solve)
        self.graph_button.clicked.connect(self.plot_graph)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.solve_button)
        btn_layout.addWidget(self.graph_button)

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
        main_layout.addWidget(self.tips_label)
        main_layout.addSpacing(15)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(self.result_label)
        self.setLayout(main_layout)
    def explain_quadratic(self,a, b, c):
        Δ = b**2 - 4 * a * c
        explanation = f"""
        <b>1. Calcul du discriminant Δ :</b><br>
        Δ = b² - 4ac = ({b})² - 4×{a}×{c} = {Δ}<br><br>
        """

        if Δ > 0:
            x1 = (-b + Δ**0.5) / (2 * a)
            x2 = (-b - Δ**0.5) / (2 * a)
            explanation += (
                "<b>2. Comme Δ &gt; 0 :</b> deux solutions réelles :<br>"
                f"x₁ = (-b + √Δ)/(2a) = ({-b} + √{Δ})/(2×{a}) = {clean(x1)}<br>"
                f"x₂ = (-b - √Δ)/(2a) = ({-b} - √{Δ})/(2×{a}) = {clean(x2)}<br>"
            )
        elif Δ == 0:
            x = -b / (2 * a)
            explanation += (
                "<b>2. Comme Δ = 0 :</b> une solution réelle double :<br>"
                f"x = -b/(2a) = {-b}/(2×{a}) = {clean(x)}<br>"
            )
        else:
            explanation += (
                "<b>2. Comme Δ &lt; 0 :</b> pas de solution réelle.<br>"
                "Les racines seraient complexes (non dans ℝ).<br>"
            )
        return explanation
    def solve(self):
        try:
            a = float(self.input_a.text())
            b = float(self.input_b.text())
            c = float(self.input_c.text())
            if a == 0:
                self.result_label.setText("❌ Ce n'est pas une équation du second degré.")
                return
            result = solve_quadratic_core(a, b, c)
            solutions = result["solutions"]
            if self.learn_mode.isChecked():
                expl = self.explain_quadratic(a, b, c)
                QMessageBox.information(self, "🧠 Explication", expl)
                self.tips_label.setText("""🔍 Identifier a, b, c : ... 🔍 Identifier a, b, c :
                                            Dans ax² + bx + c = 0 :
                                            → a est le coefficient de x²
                                            → b est le coefficient de x
                                            → c est le terme constant

                                            ❓ Le discriminant Δ :
                                             Δ = b² - 4ac → Il permet de savoir s’il y a 2 solutions, 1 seule, ou aucune.

                                            📈 Sens de la courbe :
                                            Si a > 0 → la parabole monte ⬆️
                                            Si a < 0 → la parabole descend ⬇️
""")
                self.tips_label.show()
                result = solve_quadratic_core(a, b, c)
                solutions = result["solutions"]
                sol_str = ', '.join(map(str, solutions))
                equation_str = f"{a}x² + {b}x + {c} = 0"
    
            else:
                self.tips_label.hide()
                if not solutions:
                    self.result_label.setText("🔴 Si Δ < 0 Pas de solution réelle.")
                elif len(solutions) == 1:
                    self.result_label.setText(f"🟡 Si Δ = 0 Solution double : x = {clean(solutions[0])}")
                else:
                    x1, x2 = clean(solutions[0]), clean(solutions[1])
                    self.result_label.setText(f"🟢 Si Δ > 0  Deux solutions : x₁ = {x1}, x₂ = {x2}")
        except ValueError:
            QMessageBox.warning(self, "Erreur", "Entrée invalide. Utilise des nombres.")

    def plot_graph(self):
        try:
            a = float(self.input_a.text())
            b = float(self.input_b.text())
            c = float(self.input_c.text())
            if a == 0:
                QMessageBox.warning(self, "Erreur", "a ne peut pas être 0 pour tracer une parabole.")
                return
            result = solve_quadratic_core(a, b, c)
            show_graph(a, b, c, result)
        except ValueError:
            QMessageBox.warning(self, "Erreur", "Entrée invalide. Utilise des nombres.")


