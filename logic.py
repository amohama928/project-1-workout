from PyQt6.QtWidgets import *
from gui import *
from workout import WorkoutLog
from storage import save_results


class Logic(QMainWindow, Ui_WorkoutWindow):
    """Connects the workout window's buttons to validation, rating, and saving."""
    def __init__(self) -> None:
        """Build the window from gui.py and connect the buttons."""
        super().__init__()
        self.setupUi(self)

        self.__log: WorkoutLog | None = None
        self.resultsTable.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.calculateButton.clicked.connect(lambda: self.calculate())
        self.saveButton.clicked.connect(lambda: self.save())
        self.clearButton.clicked.connect(lambda: self.clear())

    def read_day_count(self) -> int:
        """Read the number of days from the input box.

        Raises ValueError with a user-friendly message if it is not a whole
        number of 1 or more.
        """
        text = self.dayCountInput.text().strip()
        try:
            day_count = int(text)
        except ValueError:
            raise ValueError('Number of days must be a whole number.')
        if day_count < 1:
            raise ValueError('Number of days must be 1 or more.')
        return day_count

    def read_amounts(self, day_count: int) -> list[int]:
        """Read the weights or reps for each day from the input box.

        Only the first day_count values are used, like Lab 2. Raises
        ValueError if there are too few values, or if any value is not a
        whole number of 0 or more.
        """
        parts = self.amountsInput.text().split()
        if len(parts) < day_count:
            raise ValueError(
                f'You entered {len(parts)} value(s) but asked for {day_count}.'
            )
        try:
            amounts = [int(part) for part in parts[:day_count]]
        except ValueError:
            raise ValueError('Weights and reps must be whole numbers only.')
        if any(amount < 0 for amount in amounts):
            raise ValueError('Weights and reps cannot be negative.')
        return amounts

    def calculate(self) -> None:
        """Validate the input, rate each day, and show the results."""
        try:
            day_count = self.read_day_count()
            amounts = self.read_amounts(day_count)
        except ValueError as error:
            self.show_status(str(error), is_error=True)
            return

        self.__log = WorkoutLog(amounts)
        self.show_results(self.__log)
        self.show_status('Done. Click Save Results to keep these ratings.')

    def show_results(self, log: WorkoutLog) -> None:
        """Fill the table and the personal best label from a WorkoutLog."""
        rows = log.get_rows()
        self.resultsTable.setRowCount(len(rows))
        for row_index, row in enumerate(rows):
            for column_index, value in enumerate(row):
                self.resultsTable.setItem(
                    row_index, column_index, QTableWidgetItem(str(value))
                )
        self.personalBestLabel.setText(f'Personal best: {log.get_best()}')

    def save(self) -> None:
        """Save the current results to the CSV file."""
        if self.__log is None:
            self.show_status(
                'Nothing to save yet. Click Rate My Workouts first.', is_error=True
            )
            return

        try:
            save_results(self.__log.get_rows())
        except OSError as error:
            self.show_status(f'Could not save the file: {error}', is_error=True)
            return
        self.show_status('Results saved to workouts.csv.')

    def clear(self) -> None:
        """Reset the inputs, the table, and the labels."""
        self.dayCountInput.clear()
        self.amountsInput.clear()
        self.resultsTable.setRowCount(0)
        self.personalBestLabel.setText('Personal best: -')
        self.__log = None
        self.show_status('Enter the number of days and your numbers to begin.')

    def show_status(self, message: str, is_error: bool = False) -> None:
        """Show a message on the status line, in red if it is an error."""
        self.statusLabel.setStyleSheet('color: red;' if is_error else '')
        self.statusLabel.setText(message)