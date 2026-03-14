
import json, os

DATA_FILE = os.path.join(os.path.dirname(__file__), "..","data","appointments.json")

def load():
    with open(DATA_FILE) as f:
        return json.load(f)

def save(data):
    with open(DATA_FILE,"w") as f:
        json.dump(data,f,indent=2)

def check_availability(doctor):
    data = load()
    return data["slots"]

def book_appointment(patient, doctor, slot):
    data = load()

    if slot not in data["slots"]:
        return "Slot unavailable"

    data["slots"].remove(slot)
    data["appointments"].append({
        "patient": patient,
        "doctor": doctor,
        "slot": slot
    })

    save(data)

    return f"Appointment confirmed with {doctor} at {slot}"

def cancel_appointment(patient):
    data = load()

    for appt in data["appointments"]:
        if appt["patient"] == patient:
            data["slots"].append(appt["slot"])
            data["appointments"].remove(appt)
            save(data)
            return "Appointment cancelled"

    return "No appointment found"
