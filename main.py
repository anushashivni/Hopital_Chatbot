from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Load doctor data
with open("Data/doctors.json") as f:
    doctors = json.load(f)

@app.get("/doctors")
async def get_doctors():
    return JSONResponse(content=doctors)

@app.get("/availability/{doctor_id}")
async def get_availability(doctor_id: int):
    doctor = next((doc for doc in doctors if doc["id"] == doctor_id), None)
    if doctor:
        return {"doctor": doctor["name"], "availability": doctor["availability"]}
    return {"error": "Doctor not found"}
