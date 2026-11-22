from itertools import count
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StringConstraints

app = FastAPI()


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
        raise HTTPException(status_code=409, detail="Department already exist")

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

    raise HTTPException(status_code=404, detail="Department not found")


@app.patch("/departments/{department_id}")
def update_department(department_id: int, payload: DepartmentUpdate) -> Department:
    department = find_department(department_id)
    if department is not None:
        if duplicate_check(payload.name, department_id):
            raise HTTPException(status_code=409, detail="Department already exist")

        department.name = payload.name
        return department

    raise HTTPException(status_code=404, detail="Department not found")


@app.delete("/departments/{department_id}")
def delete_department(department_id: int) -> dict[str, str]:
    department = find_department(department_id)
    if department is not None:
        data.remove(department)
        return {"message": "Department Deleted successfully"}

    raise HTTPException(status_code=404, detail="Department not found")
