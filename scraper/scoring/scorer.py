import re

SENIOR_WORDS = ["senior", "staff", "lead", "principal", "director", "head", "architect"]
ENTRY_WORDS = ["junior", "intern", "trainee", "entry level", "entry-level"]


def contains_word(text, word):
    pattern = r"\b" + re.escape(word) + r"\b"
    return re.search(pattern, text) is not None


def score_job(job, keywords):

    score = 0

    title = job.get("title", "").lower()
    tags = " ".join(job.get("tags", [])).lower()
    company = job.get("company", "").lower()

    text = f"{title} {tags} {company}"

    if isinstance(keywords, str):
        keywords = [keywords]

    keywords = [k.lower() for k in keywords]

    for keyword in keywords:

        if contains_word(title, keyword):
            score += 40

        elif contains_word(tags, keyword):
            score += 25

        elif contains_word(text, keyword):
            score += 15

    tech_words = [
        "developer",
        "engineer",
        "software",
        "backend",
        "frontend",
        "full stack",
        "full-stack",
        "devops",
        "python",
        "ai"
    ]

    tech_matches = sum(
        contains_word(text, w)
        for w in tech_words
    )

    score += tech_matches * 10

    if any(contains_word(title, w) for w in SENIOR_WORDS):
        score -= 60

    elif any(contains_word(title, w) for w in ENTRY_WORDS):
        score += 30

    if (
        contains_word(text, "remote")
        or contains_word(text, "telecommuting")
    ):
        score += 5

    if job.get("source") == "Remotive":
        score += 3

    non_tech = [
        "journalist",
        "editor",
        "marketing",
        "operations",
        "support",
        "media"
    ]

    if any(
        contains_word(text, w)
        for w in non_tech
    ):
        score -= 35

    return score


def rank_jobs(jobs, keywords, min_score=35):

    ranked = []

    for job in jobs:

        score = score_job(job, keywords)

        if score < min_score:
            continue

        job_copy = job.copy()
        job_copy["score"] = score

        ranked.append(job_copy)

    ranked.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked
