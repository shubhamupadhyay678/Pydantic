from pydantic import BaseModel, Field

class Employee(BaseModel):
    name: str = Field(
        ...,
        min_length=6,
        max_length=20,
        description='Employee Name'
    )
    salary: int = Field(
        ...,
        ge=2500,
        le=46000
    )

    email: str = Field(
        default=""
    )

emp = Employee(name='shubham', salary=3000)
print(emp)

