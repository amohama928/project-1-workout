import csv
from datetime import datetime
from pathlib import Path


CSV_PATH = Path(__file__).with_name('workouts.csv')
HEADER = ['saved_at', 'day', 'amount', 'rating']


def save_results(rows: list[tuple[int, int, str]], path: Path = CSV_PATH) -> None:
    """Append workout results to the CSV file, creating it with a header if needed.

    Each row is (day, amount, rating). Every saved row is stamped with the
    date and time of the save. Raises OSError if the file cannot be written
    (for example, if it is open in another program).
    """
    is_new_file = not path.exists()
    saved_at = datetime.now().strftime('%Y-%m-%d %H:%M')

    with open(path, 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if is_new_file:
            writer.writerow(HEADER)
        for day, amount, rating in rows:
            writer.writerow([saved_at, day, amount, rating])