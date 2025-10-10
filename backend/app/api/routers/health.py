from fastapi import APIRouter
from prometheus_client import CollectorRegistry, Counter, generate_latest
from starlette.responses import PlainTextResponse

router = APIRouter()

_request_counter = Counter(
    "api_requests_total",
    "Total API requests",
    ["endpoint"],
)


@router.get("/live")
def liveness():
    _request_counter.labels(endpoint="live").inc()
    return {"status": "live"}


@router.get("/ready")
def readiness():
    _request_counter.labels(endpoint="ready").inc()
    return {"status": "ready"}


@router.get("/metrics")
def metrics():
    registry = CollectorRegistry()
    # Default registry already holds process/python metrics; generate_latest() uses it implicitly
    content = generate_latest()
    return PlainTextResponse(content, media_type="text/plain; version=0.0.4; charset=utf-8")
