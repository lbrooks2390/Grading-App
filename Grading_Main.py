from PyQt6.QtWidgets import QApplication
from Grading_Gui import Ui_MainWindow
from Grading_Logic import MainWindow


def main():
    """ Starts the application"""
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()

if __name__ == "__main__":
    main()
