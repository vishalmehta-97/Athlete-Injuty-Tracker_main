# data_loader.py
import csv
from models import Session

def load_sessions_from_csv(filename: str):
    sessions = []
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            sessions.append(Session(
                session_id=row["session_id"],
                athlete_id=row["athlete_id"],
                date=row["date"],
                duration_min=float(row["duration_min"]),
                RPE=float(row["RPE"]),
                sleep_hours=float(row["sleep_hours"]),
                soreness=float(row["soreness"]),
                mobility_score=float(row["mobility_score"]),
                notes=row.get("notes", "")
            ))
    return sessions

def save_sessions_to_csv(filename: str, sessions: list[Session]):
    with open(filename, mode='w', newline='') as csvfile:
        fieldnames = ["session_id", "athlete_id", "date", "duration_min", "RPE",
                      "sleep_hours", "soreness", "mobility_score", "notes"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for s in sessions:
            writer.writerow({
                "session_id": s.session_id,
                "athlete_id": s.athlete_id,
                "date": s.date,
                "duration_min": s.duration_min,
                "RPE": s.RPE,
                "sleep_hours": s.sleep_hours,
                "soreness": s.soreness,
                "mobility_score": s.mobility_score,
                "notes": s.notes
            })
