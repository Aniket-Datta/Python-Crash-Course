# Dates can be compared: an earlier date is "less than" a later one
from datetime import date

today = date(2024, 5, 10)      # fixed, so the output never changes
due_dates = {
    "Dune": date(2024, 5, 3),
    "Emma": date(2024, 5, 20),
    "Dracula": date(2024, 5, 9),
}

for book, due in due_dates.items():
    if due < today:
        print(f"{book} is overdue by {(today - due).days} day(s)")
