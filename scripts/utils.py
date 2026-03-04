import os
import json
from slugify import slugify

def create_account_folder(account_name):

    account_id = slugify(account_name)

    base = f"outputs/accounts/{account_id}"

    os.makedirs(f"{base}/v1", exist_ok=True)
    os.makedirs(f"{base}/v2", exist_ok=True)

    return account_id


def save_json(path, data):

    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def load_json(path):

    with open(path) as f:
        return json.load(f)