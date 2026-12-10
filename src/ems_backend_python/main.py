from fastapi import FastAPI
from ems_backend_python.routers.health import router as health_router

app = FastAPI()

app.include_router(health_router)
