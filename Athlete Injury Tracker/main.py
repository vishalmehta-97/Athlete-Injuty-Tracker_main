from models import Athlete, Session
from risk_engine import compute_daily_load, compute_acwr, compute_risk_score

# sample athlete
ath = Athlete(athlete_id="A001", name="Test Athlete", sport="Cricket")

# sample sessions list
sessions = [
    Session(session_id="S001", athlete_id="A001", date="2025-10-01", duration_min=60, RPE=5, sleep_hours=7, soreness=3, mobility_score=80),
    Session(session_id="S002", athlete_id="A001", date="2025-10-02", duration_min=65, RPE=6, sleep_hours=6, soreness=4, mobility_score=75),
    # add more sessions...
]

# compute for latest session (index 1)
daily_load = compute_daily_load(sessions[1])
acwr = compute_acwr(sessions, idx=1)
risk = compute_risk_score(acwr, sessions[1].soreness, sessions[1].sleep_hours, sessions[1].mobility_score)

print(f"Daily load: {daily_load}")
print(f"ACWR: {acwr:.2f}")
print(f"Risk score: {risk}")

from visualize import plot_athlete_data

# Visualize athlete data
plot_athlete_data(sessions)
