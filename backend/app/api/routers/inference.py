from fastapi import APIRouter

router = APIRouter()


@router.post("/predict")
def predict_stub(payload: dict):
    text = payload.get("input", "")
    return {"output": text[::-1], "latencyMs": 1}
