"https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html ; for type hinting (lists)"
"https://www.tutorialspoint.com/pyqt/pyqt_qtextbrowser.html ; for text browser"
import csv
from PyQt6.QtWidgets import QMainWindow
from Grading_Gui import Ui_MainWindow


class MainWindow(QMainWindow, Ui_MainWindow):
    """Main window for grading app."""

    def __init__(self) -> None:
        """Set up UI and connect button."""
        super().__init__()
        self.setupUi(self)

        self.pushButton.clicked.connect(self.process_grades)

    def get_grades(self, scores: list[int]) -> list[str]:
        """Return letter grades from scores."""
        best: int = max(scores)
        grades: list[str] = []
        for s in scores:
            if s >= best - 10:
                grades.append("A")
            elif s >= best - 20:
                grades.append("B")
            elif s >= best - 30:
                grades.append("C")
            elif s >= best - 40:
                grades.append("D")
            else:
                grades.append("F")
        return grades

    def save_csv(self, scores: list[int], grades: list[str]) -> None:
        """Save scores and grades to CSV."""
        with open("grades.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Student", "Score", "Grade"])
            for i in range(len(scores)):
                writer.writerow([i + 1, scores[i], grades[i]])

    def process_grades(self) -> None:
        """Handle input, grade, display, and save."""
        try:
            num: int = int(self.lineEdit_2.text())
            unprocessed_scores: list[str] = self.lineEdit.text().split()

            if len(unprocessed_scores) != num:
                self.textBrowser.setText(f"Error: Enter exactly {num} score(s)")
                return

            scores: list[int] = []
            
            for s in unprocessed_scores:
                scores.append(int(s))
            grades: list[str] = self.get_grades(scores)
            self.save_csv(scores, grades)
            self.textBrowser.clear()

            for i in range(num):
                self.textBrowser.append(f"Student {i + 1} score is {scores[i]} and grade is {grades[i]}")

        except ValueError:
            self.textBrowser.setText("Invalid input")