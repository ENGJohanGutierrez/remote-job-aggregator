from extractors.remoteok import fetch_remoteok_jobs
from extractors.remotive import fetch_remotive_jobs

from parsers.normalizer import (
    normalize_remoteok_job,
    normalize_remotive_job
)

from scoring.scorer import rank_jobs
from storage.csv_storage import save_jobs_csv


def main():

    keywords = [
        "python",
        "backend",
        "developer",
        "software",
        "engineer",
        "ai",
        "data",
        "analyst"
    ]

    remoteok_raw = fetch_remoteok_jobs()
    remotive_raw = fetch_remotive_jobs()

    print("RemoteOK:", len(remoteok_raw))
    print("Remotive:", len(remotive_raw))

    jobs = []

    for job in remoteok_raw:
        jobs.append(
            normalize_remoteok_job(job)
        )

    for job in remotive_raw:
        jobs.append(
            normalize_remotive_job(job)
        )

    print("TOTAL NORMALIZED:", len(jobs))

    ranked_jobs = rank_jobs(
        jobs,
        keywords,
        min_score=40
    )

    print("\nRanked jobs:", len(ranked_jobs))

    save_jobs_csv(ranked_jobs)

    print()

    for job in ranked_jobs[:10]:

        print(
            f"{job['title']} - "
            f"{job['company']} - "
            f"{job['source']} - "
            f"Score: {job['score']}"
        )


if __name__ == "__main__":
    main()
