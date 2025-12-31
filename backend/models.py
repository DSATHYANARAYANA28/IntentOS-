from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import datetime

class Goal(BaseModel):
    id: str
    name: str
    description: str
    priority: int  # 1-10
    deadline: Optional[str]
    resources_needed: Dict[str, float]  # e.g., {"time": 5.0, "energy": 3.0}
    status: str = "active"  # active, paused, completed
    created_at: datetime = datetime.now()

class Action(BaseModel):
    id: Optional[str]
    goal_id: str
    description: str
    scheduled_time: Optional[str]
    status: str = "pending"  # pending, in_progress, completed, failed
    created_at: datetime = datetime.now()

class Outcome(BaseModel):
    id: Optional[str]
    action_id: str
    success: bool
    feedback: str
    learned_patterns: Dict[str, any] = {}
    recorded_at: datetime = datetime.now()

class UserConstraints(BaseModel):
    available_time: float  # hours per day
    energy_level: int  # 1-10
    current_priorities: List[str]
    deadlines: List[str]
