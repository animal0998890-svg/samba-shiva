import sqlite3
import random
from datetime import datetime, timedelta

DB_PATH = "c:/Users/vramy/OneDrive/Desktop/samba shiva reddy/web/farm_portal.db"

def seed_database():
    print(f"Connecting to database at: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    print("Clearing existing data (except users)...")
    c.execute("DELETE FROM animals")
    c.execute("DELETE FROM vaccinations")
    c.execute("DELETE FROM biosecurity_events")
    c.execute("DELETE FROM activity_logs")
    
    # --- 1. Seed Animals ---
    print("Generating 85 healthy pigs...")
    for i in range(1, 86):
        c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
                  (f"PG-{i:03d}", "Pig", random.randint(2, 36), "Healthy", (datetime.now() - timedelta(days=random.randint(10, 200))).strftime("%Y-%m-%d")))
    
    print("Generating 5 sick/observation pigs...")
    c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
              ("PG-086", "Pig", 14, "Sick", datetime.now().strftime("%Y-%m-%d")))
    c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
              ("PG-087", "Pig", 12, "Observation", datetime.now().strftime("%Y-%m-%d")))
    c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
              ("PG-088", "Pig", 8, "Sick", datetime.now().strftime("%Y-%m-%d")))
              
    print("Generating 350 healthy poultry...")
    for i in range(1, 351):
        c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
                  (f"PT-A{i:03d}", "Poultry", random.randint(1, 12), "Healthy", (datetime.now() - timedelta(days=random.randint(5, 60))).strftime("%Y-%m-%d")))
                  
    print("Generating 8 sick poultry...")
    for i in range(351, 359):
         c.execute("INSERT INTO animals (animal_id, type, age, health_status, date_added) VALUES (?, ?, ?, ?, ?)",
                  (f"PT-A{i:03d}", "Poultry", random.randint(1, 12), "Observation", datetime.now().strftime("%Y-%m-%d")))

    # --- 2. Seed Vaccinations ---
    print("Generating vaccination records...")
    vaccines = ["Swine Flu (H1N1)", "Porcine Parvovirus", "Fowl Pox", "Newcastle Disease", "Avian Influenza Marker"]
    
    # 20 Historical vaccinations
    for _ in range(20):
        animal_id = f"PG-{random.randint(1, 80):03d}" if random.random() > 0.5 else f"PT-A{random.randint(1, 300):03d}"
        v_date = datetime.now() - timedelta(days=random.randint(30, 200))
        n_date = v_date + timedelta(days=random.randint(180, 365))
        c.execute("INSERT INTO vaccinations (animal_id, vaccine_name, date_administered, next_due_date) VALUES (?, ?, ?, ?)",
                  (animal_id, random.choice(vaccines), v_date.strftime("%Y-%m-%d"), n_date.strftime("%Y-%m-%d")))

    # 5 Upcoming vaccinations
    for _ in range(5):
        animal_id = f"PG-{random.randint(1, 80):03d}" if random.random() > 0.5 else f"PT-A{random.randint(1, 300):03d}"
        v_date = datetime.now() - timedelta(days=random.randint(300, 350))
        n_date = datetime.now() + timedelta(days=random.randint(2, 14)) # Due soon
        c.execute("INSERT INTO vaccinations (animal_id, vaccine_name, date_administered, next_due_date) VALUES (?, ?, ?, ?)",
                  (animal_id, random.choice(vaccines), v_date.strftime("%Y-%m-%d"), n_date.strftime("%Y-%m-%d")))
                  
    # 2 Overdue vaccinations
    for _ in range(2):
        animal_id = f"PG-{random.randint(1, 80):03d}"
        v_date = datetime.now() - timedelta(days=random.randint(400, 500))
        n_date = datetime.now() - timedelta(days=random.randint(5, 20)) # Overdue
        c.execute("INSERT INTO vaccinations (animal_id, vaccine_name, date_administered, next_due_date) VALUES (?, ?, ?, ?)",
                  (animal_id, random.choice(vaccines), v_date.strftime("%Y-%m-%d"), n_date.strftime("%Y-%m-%d")))

    # --- 3. Seed Biosecurity Events ---
    print("Generating biosecurity events...")
    # Good checklist
    c.execute("INSERT INTO biosecurity_events (event_type, description, status, score, date_logged) VALUES (?, ?, ?, ?, ?)",
              ("Daily Checklist", "Eq: True, Hyg: True, FW: True, Iso: True. Notes: All clear.", "Completed", 100, (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")))
    # Missed isolation checklist
    c.execute("INSERT INTO biosecurity_events (event_type, description, status, score, date_logged) VALUES (?, ?, ?, ?, ?)",
              ("Daily Checklist", "Eq: True, Hyg: True, FW: True, Iso: False. Notes: Isolation pen full.", "Completed", 75, (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d %H:%M:%S")))
    
    # Visitors
    c.execute("INSERT INTO biosecurity_events (event_type, description, status, score, date_logged) VALUES (?, ?, ?, ?, ?)",
              ("Visitor Log", "Visitor: Dr. Smith (Vet), Protocol Followed: Yes. Reason: Routine checkup", "Logged", 100, (datetime.now() - timedelta(hours=5)).strftime("%Y-%m-%d %H:%M:%S")))
    c.execute("INSERT INTO biosecurity_events (event_type, description, status, score, date_logged) VALUES (?, ?, ?, ?, ?)",
              ("Visitor Log", "Visitor: Feed Delivery, Protocol Followed: No. Reason: Dropped off pallets at gate", "Logged", 0, (datetime.now() - timedelta(days=1, hours=2)).strftime("%Y-%m-%d %H:%M:%S")))


    # --- 4. Seed Activity Logs ---
    print("Generating activity logs...")
    logs = [
        "System maintenance completed.",
        "Dr. Smith (Vet) accessed portal.",
        "Bulk feed quality approved.",
        "Weekly sanitation deep clean finished in Zone A.",
        "Water pH levels tested and adjusted."
    ]
    for i, log in enumerate(logs):
        c.execute("INSERT INTO activity_logs (activity, date_logged) VALUES (?, ?)",
                  (log, (datetime.now() - timedelta(hours=(i*6)+1)).strftime("%Y-%m-%d %H:%M:%S")))


    conn.commit()
    conn.close()
    print("Database successfully seeded with rich demo data!")

if __name__ == "__main__":
    seed_database()
