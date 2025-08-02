import json

def get_fight_data(from_backup=False):
    if from_backup:
        with open("backup_event.json", "r") as f:
            return json.load(f)
    try:
        # Simulate fetching real data (placeholder)
        raise Exception("Blocked by site")  # Comment this out for real use
    except:
        with open("backup_event.json", "r") as f:
            return json.load(f)