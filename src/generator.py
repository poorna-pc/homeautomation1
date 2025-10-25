import os
import random
import pandas as pd
from datetime import datetime

# Room, people, and pet data
ROOMS = ["Living Room", "Bedroom", "Kitchen", "Bathroom", "Garage", "Balcony", "Dining Room", "Study Room"]
PEOPLE = [f"Person_{i}" for i in range(1, 11)]  # Simulating 10 people for example
PETS = [f"Pet_{i}" for i in range(1, 6)]  # Simulating 5 pets (e.g., dogs, cats)

DEVICES = {
    "Light": ["ON", "OFF", "DIMMED"],
    "Fan": ["ON", "OFF", "SPEED_LOW", "SPEED_MEDIUM", "SPEED_HIGH"],
    "AC": ["ON", "OFF", "COOLING", "HEATING", "AUTO"],
    "Heater": ["ON", "OFF", "LOW", "MEDIUM", "HIGH"],
    "TV": ["ON", "OFF", "NETFLIX", "YOUTUBE", "HDMI"],
    "Fridge": "TEMP",
    "Washing Machine": ["IDLE", "RUNNING", "RINSING", "SPINNING", "COMPLETED"],
    "Door Sensor": ["OPEN", "CLOSED"],
    "Window Sensor": ["OPEN", "CLOSED"],
    "Motion Sensor": ["DETECTED", "NOT DETECTED"],
    "Smart Plug": ["ON", "OFF"],
    "Smoke Detector": ["NORMAL", "ALARM"],
    "Energy Meter": "POWER",
}

def generate_event(timestamp):
    room = random.choice(ROOMS)
    person_ids = random.sample(PEOPLE, random.randint(1, 3))  # Randomly assign 1-3 people to a room
    pet_ids = random.sample(PETS, random.randint(0, 2))  # Randomly assign 0-2 pets to a room
    
    occupant_count = len(person_ids)
    pet_count = len(pet_ids)
    
    hour = timestamp.hour
    day_of_week = timestamp.weekday()  # 0 = Monday, 6 = Sunday

    situation = random.choice([
        "Watching TV", "Eating dinner", "Reading a book", "Sleeping", "Playing with pets", "Working", "Relaxing"
    ])

    return {
        "timestamp": timestamp,
        "room": room,
        "occupant_ids": ",".join(person_ids),
        "pet_ids": ",".join(pet_ids),
        "occupant_count": occupant_count,
        "pet_count": pet_count,
        "hour": hour,
        "day_of_week": day_of_week,
        "situation": situation
    }

def generate_smart_home_data(n, cadence_seconds=5, out_dir="../data"):
    start_time = datetime.now()
    timestamps = pd.date_range(start=start_time, periods=n, freq=f"{cadence_seconds}s")

    events = [generate_event(ts) for ts in timestamps]
    df = pd.DataFrame(events)

    file_name = f"smart_home_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    file_path = os.path.join(out_dir, file_name)

    df.to_csv(file_path, index=False)
    return file_path
