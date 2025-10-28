from datetime import datetime
import sys
from ui_linear import LinearSolver
from ui_quadratic import QuadraticSolver
from ui_log import LogarithmicSolver
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtCore import Qt
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Résolution d'Équation")
        self.setGeometry(300, 150, 500, 400)
        self.set_styles()
        self.setup_ui()
    def set_styles(self):
        self.setStyleSheet(open("dark_theme.qss").read())

    def setup_ui(self):
        font = QFont("Lato", 12)

        self.title = QLabel("Quel type d’équation veux-tu résoudre ?")
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)
        
        self.solve_linear_eq = QPushButton("1er degré (ax + b = 0)")
        self.solve_quadratic_eq = QPushButton("2nd degré (ax² + bx + c = 0)")
        self.solve_log_eq = QPushButton("équations logarithmiques")
        self.solve_linear_eq.clicked.connect(self.linear)
        self.solve_quadratic_eq.clicked.connect(self.quadratic)
        self.solve_log_eq.clicked.connect(self.logarithmic)

        layout = QVBoxLayout()
        layout.addWidget(self.title)
        
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.solve_linear_eq)
        btn_layout.addWidget(self.solve_quadratic_eq)
        btn_layout.addWidget(self.solve_log_eq)

        layout.addLayout(btn_layout)
        self.setLayout(layout)
    def linear(self):
        self.window_linear = LinearSolver()
        self.window_linear.show()
    def quadratic(self):
        self.window_quadratic = QuadraticSolver()
        self.window_quadratic.show()
    def logarithmic(self):
        self.window_logarithmic = LogarithmicSolver()
        self.window_logarithmic.show()
 



