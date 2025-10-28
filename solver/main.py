if __name__ == "__main__":
    import sys
    from PyQt5.QtWidgets import QApplication

    app = QApplication(sys.argv)
    from main_window import MainWindow
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
