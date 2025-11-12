from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Athlete:
    athlete_id:str
    name:str
    sport:str
    past_injuries: Optional[List[str]]=None

    def __post_init__(self):
        if self.past_injuries is None:
            self.past_injuries =[]

@dataclass
class Session:
    session_id: str
    athlete_id: str
    date: str  # YYYY-MM-DD
    duration_min: float
    RPE: float
    sleep_hours: float
    soreness: float
    mobility_score: float
    notes: Optional[str] = ""