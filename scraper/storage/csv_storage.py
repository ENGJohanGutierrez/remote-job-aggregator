import csv
import os

def save_jobs_csv(jobs, filepath="data/jobs.csv"):

    if not jobs:
        print("No jobs to save.")
        return

    os.makedirs("data", exist_ok=True)

    with open(filepath, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(f, fieldnames=jobs[0].keys())
        writer.writeheader()
        writer.writerows(jobs)

    print(f"{len(jobs)} jobs saved to {filepath}")
