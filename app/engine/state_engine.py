from app.models.schemas import BehaviorLogs, UserState


def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def compute_state(logs: BehaviorLogs) -> UserState:
    planned = max(logs.workouts_planned, 1)
    done = min(logs.workouts_done, planned)

    completion = done / planned
    missed_penalty = clamp(logs.missed_days / 7.0)
    consistency = clamp(completion - 0.25 * missed_penalty)

    soreness_component = clamp((logs.soreness_1_10 - 1) / 9.0)   # 0..1
    sleep_component = clamp((7.0 - logs.avg_sleep_hours) / 4.0)  # <=3h under => ~1
    calorie_component = clamp(abs(logs.calories_over_target_week) / 2500.0)

    fatigue = clamp(0.45 * soreness_component + 0.40 * sleep_component + 0.15 * calorie_component)

    raw_recovery = (1.0 - fatigue) + (0.15 * consistency)
    recovery = clamp(raw_recovery)

    if consistency >= 0.75 and fatigue <= 0.45:
        trend = "improving"
    elif consistency <= 0.45 or fatigue >= 0.70:
        trend = "declining"
    else:
        trend = "stable"

    return UserState(
        consistencyScore=round(consistency, 2),
        fatigueScore=round(fatigue, 2),
        recoveryScore=round(recovery, 2),
        trend=trend,
    )
