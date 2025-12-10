import statistics
from models import Session

def compute_daily_load(session: Session) -> float:
    return session.duration_min * session.RPE

def mean_load(loads: list[float]) -> float:
    return statistics.mean(loads) if loads else 0.0

def compute_acwr(sessions: list[Session], idx: int, acute_days: int = 7, chronic_days: int = 28) -> float:
    # sessions should be sorted by date ascending
    # idx is the index of the *current session*
    loads = [compute_daily_load(s) for s in sessions]
    # compute acute: last `acute_days` before current
    start_acute = max(0, idx - acute_days)
    acute = mean_load(loads[start_acute:idx])
    start_chronic = max(0, idx - chronic_days)
    chronic = mean_load(loads[start_chronic:idx])
    if chronic < 1e-6:
        return 1.0
    return acute / chronic

def normalize(x: float, max_val: float) -> float:
    return max(0.0, min(1.0, x / max_val))

def compute_risk_score(acwr: float, soreness: float, sleep_hours: float, mobility_score: float) -> float:
    # Example weights
    acwr_score = 0.0
    if acwr > 1.0:
        acwr_score = normalize((acwr - 1.0) / (2.0 - 1.0), 1.0)
    soreness_score = normalize(soreness, 10.0)
    sleep_penalty = normalize(max(0.0, 8.0 - sleep_hours), 8.0)
    mobility_penalty = 1.0 - normalize(mobility_score, 100.0)
    risk = (0.4 * acwr_score + 0.3 * soreness_score +
            0.15 * sleep_penalty + 0.15 * mobility_penalty) * 100.0
    return round(risk, 1)


def compare_risk_score(acwr:float

