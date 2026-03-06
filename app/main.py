from fastapi import FastAPI, HTTPException
from app.models.schemas import RecalibrateRequest, RecalibrateResponse, LLMPlanOutput, UserState
from app.engine.state_engine import compute_state
from app.engine.chain import run_recalibration

app = FastAPI(title="Adaptive Fitness AI Engine", version="1.0.0")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/v1/recalibrate", response_model=RecalibrateResponse)
def recalibrate(payload: RecalibrateRequest):

    state: UserState = compute_state(payload.logs)

    try:
        result = run_recalibration(payload, state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recalibration failed: {str(e)}")

    return RecalibrateResponse(
        state=state,
        adjustments=result.adjustments,
        updated_plan=result.updated_plan,
        message=result.message,
    )