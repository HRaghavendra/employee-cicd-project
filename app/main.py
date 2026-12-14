from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Employee Management API",
    version="1.0.0"
)

employees = [
    {"id": 1, "name": "Ravi", "department": "AI"},
    {"id": 2, "name": "Kiran", "department": "Engineering"},
    {"id": 3, "name": "Arjun", "department": "Data"}
]


@app.get("/")
def home():
    return {"message": "Employee API v2 is running!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


@app.post("/employees")
def add_employee(employee: dict):

    employees.append(employee)

    return {
        "message": "Employee added successfully",
        "employee": employee
    }