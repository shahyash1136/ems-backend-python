from itertools import count
from typing import Annotated

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, StringConstraints

app = FastAPI()


class AppError(Exception):
    status_code = 500
    code = "INTERNAL_ERROR"

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class NotFoundError(AppError):
    status_code = 404
    code = "NOT_FOUND"


class DuplicateError(AppError):
    status_code = 409
    code = "DUPLICATE_VALUE"


DEPARTMENT_NOT_FOUND = "Department not found"
DEPARTMENT_EXISTS = "Department already exists"


def error_body(
    code: str, message: str, fields: list[dict[str, str]] | None = None
) -> dict[str, Any]:
    return {"code": code, "message": message, "fields": fields or []}


@app.exception_handler(AppError)
def handle_app_error(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code, content=error_body(exc.code, exc.message)
    )


@app.exception_handler(RequestValidationError)
def handle_validation_error(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    fields = [
        {"field": str(err["loc"][-1]), "message": err["msg"]} for err in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content=error_body("VALIDATION_ERROR", "Invalid request", fields),
    )


@app.get("/health")
def health() -> dict[str, bool]:
    return {"up": True}


class DepartmentCreate(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class DepartmentUpdate(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class Department(BaseModel):
    id: int
    name: str


data: list[Department] = []
next_id = count(start=1)


def duplicate_check(name: str, ignore_id: int | None) -> bool:
    for department in data:
        if department.id != ignore_id and name.casefold() == department.name.casefold():
            return True
    return False


def find_department(department_id: int) -> Department | None:
    for department in data:
        if department_id == department.id:
            return department
    return None


@app.post("/departments", status_code=201)
def create_department(payload: DepartmentCreate) -> Department:

    if duplicate_check(payload.name, None):
        raise DuplicateError(DEPARTMENT_EXISTS)

    new_department = Department(id=next(next_id), name=payload.name)
    data.append(new_department)
    return new_department


@app.get("/departments")
def get_departments() -> list[Department]:
    return data


@app.get("/departments/{department_id}")
def get_department(department_id: int) -> Department:

    department = find_department(department_id)
    if department is not None:
        return department

    raise NotFoundError(DEPARTMENT_NOT_FOUND)


@app.patch("/departments/{department_id}")
def update_department(department_id: int, payload: DepartmentUpdate) -> Department:
    department = find_department(department_id)
    if department is not None:
        if duplicate_check(payload.name, department_id):
            raise DuplicateError(DEPARTMENT_EXISTS)

        department.name = payload.name
        return department

    raise NotFoundError(DEPARTMENT_NOT_FOUND)


@app.delete("/departments/{department_id}")
def delete_department(department_id: int) -> dict[str, str]:
    department = find_department(department_id)
    if department is not None:
        data.remove(department)
        return {"message": "Department Deleted successfully"}

    raise NotFoundError(DEPARTMENT_NOT_FOUND)
