from fastapi import APIRouter

from .health import router as health_router
from .datasets import router as datasets_router
from .training import router as training_router
from .models import router as models_router
from .inference import router as inference_router

api_router = APIRouter()
api_router.include_router(health_router, tags=["health"], prefix="/health")
api_router.include_router(datasets_router, tags=["datasets"], prefix="/datasets")
api_router.include_router(training_router, tags=["training"], prefix="/training")
api_router.include_router(models_router, tags=["models"], prefix="/models")
api_router.include_router(inference_router, tags=["inference"], prefix="/inference")
