from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI()

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Input data structure
class StudentData(BaseModel):
    Study_Hours: int
    Attendance: int

@app.get("/")
def home():
    return {"message": "Student Result Prediction API is running"}

@app.post("/predict")
def predict(data: StudentData):
    prediction = model.predict([[data.Study_Hours, data.Attendance]])
    
    result = "Pass" if prediction[0] == 1 else "Fail"
    return {"Prediction": result}
