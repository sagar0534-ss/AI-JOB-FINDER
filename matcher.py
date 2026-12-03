from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def score_jobs(resume_text, jobs):
    if not jobs:
        return []
    documents = [resume_text] + [
        " ".join([j.get("title", ""), j.get("company", ""), j.get("description", ""), j.get("location", "")])
        for j in jobs
    ]
    matrix = TfidfVectorizer(stop_words="english", max_features=12000, ngram_range=(1, 2)).fit_transform(documents)
    sims = cosine_similarity(matrix[0:1], matrix[1:]).flatten()
    results = []
    for job, sim in zip(jobs, sims):
        terms = set((job.get("title", "") + " " + job.get("description", "")).lower().split())
        resume_terms = set(resume_text.lower().split())
        matched = sorted(t.strip(".,:;()[]") for t in terms & resume_terms if len(t) > 2)[:12]
        item = dict(job)
        item["match_score"] = round(float(sim) * 100)
        item["matched_terms"] = matched
        results.append(item)
    return sorted(results, key=lambda x: x["match_score"], reverse=True)
