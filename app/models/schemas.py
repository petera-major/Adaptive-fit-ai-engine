from pydantic import BaseModel, Field
from typing import List, Literal, Optional, Dict


class UserProfile(BaseModel):
    user_id: str
    goal: Literal["fat_loss", "muscle_gain", "recomp", "strength", "endurance"]
    height_cm: float
    weight_kg: float
    experience: Literal["beginner", "intermediate", "advanced"] = "beginner"
    days_per_week_preference: int = Field(ge=1, le=7, default=4)
    injuries: List[str] = []
    equipment: List[str] = ["gym"]
    notes: Optional[str] = None


class BehaviorLogs(BaseModel):
    workouts_planned: int = Field(ge=0, default=0)
    workouts_done: int = Field(ge=0, default=0)
    missed_days: int = Field(ge=0, default=0)
    avg_sleep_hours: float = Field(ge=0, le=24, default=7)
    soreness_1_10: int = Field(ge=1, le=10, default=3)
    calories_over_target_week: int = 0     
    steps_avg: Optional[int] = None


class RecalibrateRequest(BaseModel):
    user: UserProfile
    logs: BehaviorLogs
    current_plan: Dict = {}
    session_id: Optional[str] = None 


class UserState(BaseModel):
    consistencyScore: float
    fatigueScore: float
    recoveryScore: float
    trend: Literal["improving", "stable", "declining"]


class Adjustments(BaseModel):
    strategy: Literal["deload", "maintain", "ramp", "rebuild_consistency"]
    days_per_week: int
    session_minutes: int
    cardio: str
    intensity: str
    notes: List[str]


class DayPlan(BaseModel):
    day: str
    focus: str
    exercises: List[str]


class UpdatedPlan(BaseModel):
    week: List[DayPlan]


class LLMPlanOutput(BaseModel):
    """What the LLM is asked to produce — no state, to prevent drift."""
    adjustments: Adjustments
    updated_plan: UpdatedPlan
    message: str


class RecalibrateResponse(BaseModel):
    """Full API response: deterministic state scores + LLM-generated plan."""
    state: UserState         
    adjustments: Adjustments
    updated_plan: UpdatedPlan
    message: str
