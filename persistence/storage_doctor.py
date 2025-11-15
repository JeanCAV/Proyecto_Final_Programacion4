import json
import os
from model.doctor import Doctor

DATA_FILE = "data/doctores.json"

def save_doctors(doctors_list):
    data = [doctor.to_dict() for doctor in doctors_list]
    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def load_doctors():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        return [Doctor.from_dict(item) for item in data]