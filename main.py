from fastapi import FastAPI,HTTPException
from models import Employee, Promotion
from mongoengine import connect, LongField

connect(
    db="employeedb",
    host="mongodb+srv://admin:admin@cluster0.teul3as.mongodb.net/?appName=Cluster0"
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World removal"}


@app.delete("/employee")
def delete_employee(id : int):
    emp = Employee.objects(ID= id).first()
    if emp is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    emp.delete()
    return {"status": "success", "id": emp.ID}





