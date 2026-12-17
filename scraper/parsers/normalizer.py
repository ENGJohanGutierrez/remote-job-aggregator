from utils.helpers import clean_text


def normalize_remoteok_job(job):

    return {
        "title": clean_text(job.get("position", "")),
        "company": clean_text(job.get("company", "")),
        "location": job.get("location", ""),
        "salary_min": job.get("salary_min", 0),
        "salary_max": job.get("salary_max", 0),
        "tags": job.get("tags", []),
        "url": job.get("url", ""),
        "source": "RemoteOK"
    }


def normalize_remotive_job(job):

    return {
        "title": clean_text(job.get("title", "")),
        "company": clean_text(job.get("company_name", "")),
        "location": job.get(
            "candidate_required_location",
            ""
        ),
        "salary_min": None,
        "salary_max": None,
        "tags": job.get("tags", []),
        "url": job.get("url", ""),
        "source": "Remotive"
    }
