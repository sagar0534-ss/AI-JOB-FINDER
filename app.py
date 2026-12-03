import streamlit as st
import pandas as pd
from pathlib import Path
from src.resume_parser import extract_resume_text, extract_profile
from src.jobs import fetch_jobs
from src.matcher import score_jobs
from src.tracker import init_db, add_application, get_applications, update_status
from src.apply_assistant import open_application_page

st.set_page_config(page_title="AI Smart Job Finder", page_icon="💼", layout="wide")
init_db()

st.title("💼 AI-Based Smart Job Finder & Apply Assistant")
st.caption("Upload your resume • Discover relevant jobs • Review matches • Track applications")

with st.sidebar:
    st.header("Your job preferences")
    location = st.text_input("Preferred location", "India")
    keywords = st.text_input("Target role / keywords", "Python Developer, Data Analyst, ML Engineer")
    min_score = st.slider("Minimum match score", 0, 100, 35)
    st.divider()
    st.info("LinkedIn and Indeed are not scraped. This starter uses public job feeds and lets you open official application pages safely.")

tab1, tab2, tab3 = st.tabs(["🔎 Find jobs", "📌 Application tracker", "ℹ️ Setup & limitations"])

with tab1:
    resume_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
    if resume_file:
        try:
            resume_text = extract_resume_text(resume_file)
            profile = extract_profile(resume_text)
            st.success("Resume read successfully.")
            with st.expander("Extracted profile (check it before applying)", expanded=True):
                st.write("**Skills detected:**", ", ".join(profile["skills"]) or "No skills detected — add them to your resume.")
                st.write("**Education / experience keywords:**", ", ".join(profile["keywords"][:25]))
            st.session_state["resume_text"] = resume_text
            st.session_state["profile"] = profile
        except Exception as e:
            st.error(f"Could not read resume: {e}")
    else:
        st.session_state.pop("resume_text", None)
        st.session_state.pop("profile", None)

    if st.button("Search and match jobs", type="primary", disabled=not bool(st.session_state.get("resume_text"))):
        with st.spinner("Fetching jobs and calculating resume match scores..."):
            jobs = fetch_jobs(location=location, keywords=keywords)
            scored = score_jobs(st.session_state["resume_text"], jobs)
            st.session_state["jobs"] = scored
    if "jobs" in st.session_state:
        jobs = [j for j in st.session_state["jobs"] if j["match_score"] >= min_score]
        st.subheader(f"{len(jobs)} matching jobs")
        if not jobs:
            st.warning("No jobs meet this score. Lower the minimum score or broaden your keywords/location.")
        for i, job in enumerate(jobs):
            with st.container(border=True):
                c1, c2 = st.columns([5, 1])
                with c1:
                    st.subheader(job["title"])
                    st.write(f"**{job['company']}** · {job['location']} · Source: {job['source']}")
                with c2:
                    st.metric("Match", f"{job['match_score']}%")
                st.write(job.get("description", "")[:700] + ("…" if len(job.get("description", "")) > 700 else ""))
                st.caption("Skills / matching terms: " + (", ".join(job.get("matched_terms", [])) or "Not detected"))
                st.markdown(f"[Open official job page]({job['url']})")
                a, b = st.columns(2)
                with a:
                    if st.button("Save to tracker", key=f"save_{i}"):
                        add_application(job["title"], job["company"], job["url"], job["match_score"], "Shortlisted")
                        st.success("Saved to application tracker.")
                with b:
                    if st.button("Open application assistant", key=f"open_{i}"):
                        result = open_application_page(job["url"])
                        if result:
                            st.info(result)

with tab2:
    st.subheader("Your applications")
    rows = get_applications()
    if rows:
        df = pd.DataFrame(rows, columns=["ID", "Job title", "Company", "Job URL", "Match score", "Status", "Added"])
        st.dataframe(df, use_container_width=True, hide_index=True,
                     column_config={"Job URL": st.column_config.LinkColumn("Job URL")})
        ids = [r[0] for r in rows]
        selected_id = st.selectbox("Select application ID", ids)
        new_status = st.selectbox("Update status", ["Shortlisted", "Form prepared", "Applied", "Interview", "Rejected", "Offer"])
        if st.button("Update status"):
            update_status(selected_id, new_status)
            st.success("Status updated. Refresh the page to see the change.")
    else:
        st.info("No applications saved yet. Find jobs and select “Save to tracker”.")

with tab3:
    st.subheader("What this version does")
    st.markdown("""
- Reads PDF and DOCX resumes locally.
- Detects common technical skills and extracts searchable text.
- Searches public job feeds (Arbeitnow and RemoteOK) and ranks results using TF-IDF cosine similarity.
- Stores shortlisted applications in a local SQLite database.
- Opens the employer's application page in Chrome for assisted completion.

**Important:** This is a working starter/MVP, not a promise of universal one-click auto-apply. LinkedIn and Indeed restrict automated scraping and may require login, CAPTCHA, OTP, or other checks. This app does not bypass those controls. It does not click the final Submit button; review each form and submit it yourself. Never store passwords, OTPs, bank details, or government ID numbers in this app.
    """)
    st.code("streamlit run app.py", language="bash")
