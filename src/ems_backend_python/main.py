from fastapi import FastAPI
from ems_backend_python.routers.health import router as health_router
from ems_backend_python.routers.department import router as department_router

app = FastAPI()

app.include_router(health_router, prefix="/health", tags=["health"])
app.include_router(department_router, prefix="/departments", tags=["departments"])
