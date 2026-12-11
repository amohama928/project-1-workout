# Workout Tracker

Enter the weight or reps for each day. The app finds your personal best and rates each day, then saves the results to workouts.csv.

## Run it
1. Install PyQt6: `python -m pip install -r requirements.txt`
2. Run `main.py`

## Files
- `main.py`: starts the app
- `gui.py`: generated from `workout_window.ui` with pyuic6 (Qt Designer is only needed to edit the layout)
- `logic.py`: button events and input validation
- `workout.py`: the classes that rate each day
- `storage.py`: saves results to the CSV
- '# workout_window.ui' is included to show Qt Designer was used. Qt Designer is not needed to run the app, since gui.py is the converted file.