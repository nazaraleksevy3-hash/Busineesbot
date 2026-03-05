
import json



def add_data(user_id, cost, target, category):
    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    user_id = str(user_id)

    if user_id not in data:
        data[user_id] = []

    data[user_id].append({
        "cost": cost,
        "target": target,
        "category": category
    })

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def get_data(user_id):
    user_id = str(user_id)

    with open("data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return data.get(user_id, [])
