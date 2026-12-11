class ScoreSheet:
    """Holds a list of scores and rates each one against the best score.

    The rating rule is the one from Lab 2: a score gets the first label if it
    is within CUTOFF_STEP of the best, the second label if it is within
    2 * CUTOFF_STEP, and so on. Anything lower gets the last label.
    """

    CUTOFF_STEP = 10
    LABELS = ['A', 'B', 'C', 'D', 'F']

    def __init__(self, scores: list[int]) -> None:
        """Store the scores in a private list.

        Raises ValueError if the list is empty.
        """
        if len(scores) == 0:
            raise ValueError('At least one score is required.')
        self.__scores = list(scores)

    def get_scores(self) -> list[int]:
        """Return a copy of the scores so outside code cannot change them."""
        return list(self.__scores)

    def get_best(self) -> int:
        """Return the highest score."""
        return max(self.__scores)

    def rate(self, score: int) -> str:
        """Return the label for one score, based on how far it is below the best."""
        best = self.get_best()
        # Every label except the last has a cutoff: best - 10, best - 20, ...
        for position, label in enumerate(self.LABELS[:-1], start=1):
            if score >= best - self.CUTOFF_STEP * position:
                return label
        return self.LABELS[-1]


class WorkoutLog(ScoreSheet):
    """A ScoreSheet for workouts: one score per day, with workout labels."""

    LABELS = ['Peak', 'Strong', 'Solid', 'Okay', 'Rest Day']

    def get_rows(self) -> list[tuple[int, int, str]]:
        """Return one (day, amount, rating) tuple for each day, starting at day 1."""
        return [
            (day, amount, self.rate(amount))
            for day, amount in enumerate(self.get_scores(), start=1)
        ]