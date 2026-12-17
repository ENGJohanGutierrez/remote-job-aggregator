import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scraper"))

from scoring.scorer import rank_jobs, score_job


def make_job(title):
    return {"title": title, "company": "Acme", "tags": ["python"], "source": "RemoteOK"}


def test_junior_scores_higher_than_senior():
    keywords = ["python", "developer"]
    junior = score_job(make_job("Junior Python Developer"), keywords)
    senior = score_job(make_job("Senior Python Developer"), keywords)
    assert junior > senior


def test_rank_jobs_drops_low_scores_and_sorts():
    jobs = [make_job("Marketing Editor"), make_job("Python Developer"), make_job("Junior Python Developer")]
    ranked = rank_jobs(jobs, ["python", "developer"], min_score=40)
    assert [j["title"] for j in ranked] == ["Junior Python Developer", "Python Developer"]
