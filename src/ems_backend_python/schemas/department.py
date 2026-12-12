from datetime import time
from typing import Annotated

from pydantic import BaseModel, Field


class Department(BaseModel):
    id: Annotated[
        int,
        Field(description="Unique ID of the department", examples=[1]),
    ]
    name: Annotated[
        str,
        Field(description="Name of the department", examples=["Engineering"]),
    ]
    created_at: Annotated[
        time,
        Field(
            description="Time the department was created, with time zone",
            examples=["18:41:50+05:30"],
        ),
    ]
    updated_at: Annotated[
        time,
        Field(
            description="Time the department was last updated, with time zone",
            examples=["18:41:50+05:30"],
        ),
    ]
    is_active: Annotated[
        bool,
        Field(
            description="Whether the department is active (false means deactivated)",
            examples=[True],
        ),
    ]


class CreateDepartment(BaseModel):
    name: Annotated[
        str,
        Field(description="Name of the department", examples=["Engineering"]),
    ]
    is_active: Annotated[
        bool,
        Field(
            default=True,
            description="Whether the department is active (false means deactivated)",
            examples=[True],
        ),
    ]


class DepartmentList(BaseModel):
    data: Annotated[
        list[Department],
        Field(description="List of departments"),
    ]
