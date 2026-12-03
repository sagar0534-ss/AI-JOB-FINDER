import requests
from urllib.parse import quote

TIMEOUT = 20

def _clean(text):
    return (text or "").replace("<br>", " ").replace("<br/>", " ").replace("<p>", " ").replace("</p>", " ").strip()

def fetch_jobs(location="India", keywords="Python Developer, Data Analyst, ML Engineer"):
    jobs, seen = [], set()
    terms = [x.strip() for x in keywords.split(",") if x.strip()]
    # Public Arbeitnow feed; results are filtered locally by role/location.
    try:
        data = requests.get("https://www.arbeitnow.com/api/job-board-api", timeout=TIMEOUT).json()
        for x in data.get("data", []):
            title = x.get("title", "")
            loc = x.get("location", "")
            blob = (title + " " + loc + " " + x.get("description", "")).lower()
            if terms and not any(t.lower() in blob for t in terms):
                continue
            if location and location.lower() not in ("anywhere", "all") and location.lower() not in loc.lower():
                # Keep remote jobs and jobs with no location label.
                if not x.get("remote", False) and loc:
                    continue
            url = x.get("url", "")
            if url and url not in seen:
                seen.add(url)
                jobs.append({"title": title, "company": x.get("company_name", "Not listed"),
                             "location": loc or ("Remote" if x.get("remote") else "Not specified"),
                             "description": _clean(x.get("description", "")),
                             "url": url, "source": "Arbeitnow"})
    except Exception:
        pass

    # RemoteOK public feed (remote roles; use its published job links).
    try:
        data = requests.get("https://remoteok.com/api", headers={"User-Agent": "AIJobFinder/1.0 contact: local-user"}, timeout=TIMEOUT).json()
        for x in data[1:] if isinstance(data, list) else []:
            title = x.get("position", "")
            blob = (title + " " + x.get("description", "") + " " + " ".join(x.get("tags", []))).lower()
            if terms and not any(t.lower() in blob for t in terms):
                continue
            url = x.get("url", "")
            if url and url not in seen:
                seen.add(url)
                jobs.append({"title": title, "company": x.get("company", "Not listed"),
                             "location": "Remote", "description": _clean(x.get("description", "")),
                             "url": url, "source": "RemoteOK"})
    except Exception:
        pass
    return jobs
