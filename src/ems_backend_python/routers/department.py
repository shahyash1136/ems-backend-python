from fastapi import APIRouter, HTTPException, Path, status

from ems_backend_python.db.database import conn, cursor
from ems_backend_python.schemas.department import (
    CreateDepartment,
    Department,
    DepartmentList,
)

router = APIRouter()


@router.get("")
def get_departments() -> DepartmentList:
    cursor.execute("SELECT * FROM department")
    departments = cursor.fetchall()
    return DepartmentList(data=departments)


@router.get("/{department_id}")
def get_department(
    department_id: int = Path(description="ID of the department in DB", examples=[1]),
) -> Department:
    cursor.execute("SELECT * FROM department WHERE id=%s", (department_id,))
    department = cursor.fetchone()
    if department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Department with id: {department_id} was not found",
        )
    return department


@router.post("", status_code=status.HTTP_201_CREATED)
def create_department(department: CreateDepartment) -> Department:
    cursor.execute(
        """INSERT INTO department (name, is_active) VALUES (%s, %s) RETURNING *""",
        (department.name, department.is_active),
    )
    new_department = cursor.fetchone()
    conn.commit()
    return new_department


@router.patch("/{department_id}")
def update_department(
    department_id: int = Path(description="ID of the department in DB", examples=[1]),
) -> None:
    pass


@router.delete("/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(
    department_id: int = Path(description="ID of the department in DB", examples=[1]),
) -> None:
    cursor.execute("DELETE FROM department WHERE id=%s RETURNING *", (department_id,))
    deleted_department = cursor.fetchone()
    conn.commit()

    if deleted_department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Department with id: {department_id} was not found",
        )
