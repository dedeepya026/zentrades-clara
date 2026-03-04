import os
import subprocess

folder = "data/onboarding_calls"

for file in os.listdir(folder):

    account_id = file.replace("_onboarding.txt","")

    path = f"{folder}/{file}"

    subprocess.run([
        "python",
        "scripts/extract_onboarding.py",
        path,
        account_id
    ])

    subprocess.run([
        "python",
        "scripts/generate_diff.py",
        account_id
    ])