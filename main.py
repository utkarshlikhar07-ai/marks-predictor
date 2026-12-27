from fastapi import FastAPI
from pathlib import Path
from schema import student
import pandas as pd
from fastapi.responses import FileResponse
import joblib
app=FastAPI()
BASE_DIR = Path(__file__).resolve().parent
model=joblib.load(BASE_DIR / "best_student_model.pkl")
@app.get("/")
def home():
    return FileResponse(BASE_DIR / "index.html")

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/calculate")
def process(data:student):
    di=data.model_dump()
    x=pd.DataFrame([di])
    ans=model.predict(x)
    if ans[0]>100: 
        ans[0]=100
    return {
        "predicted_marks": round(float(ans[0]), 2),
        "total_marks": 100
    }
