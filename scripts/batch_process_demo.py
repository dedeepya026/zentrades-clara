import os
import subprocess

demo_folder = "data/demo_calls"

for file in os.listdir(demo_folder):

    path = f"{demo_folder}/{file}"

    subprocess.run([
        "python",
        "scripts/extract_demo.py",
        path
    ])