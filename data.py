import json

def load_data():
    with open("assets/startups.json", "r") as file:
        return json.load(file)