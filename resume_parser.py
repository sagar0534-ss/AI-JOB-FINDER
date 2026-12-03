import re
import io
import fitz
from docx import Document

SKILLS = [
    "python", "java", "c++", "sql", "mysql", "excel", "power bi", "tableau",
    "machine learning", "deep learning", "nlp", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "streamlit", "flask", "django", "html", "css",
    "javascript", "react", "git", "github", "aws", "azure", "docker",
    "data analysis", "data visualization", "statistics", "linux", "communication"
]

def extract_resume_text(uploaded_file):
    data = uploaded_file.getvalue()
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        doc = fitz.open(stream=data, filetype="pdf")
        return "\n".join(page.get_text() for page in doc).strip()
    if name.endswith(".docx"):
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs).strip()
    raise ValueError("Only PDF and DOCX files are supported.")

def extract_profile(text):
    low = text.lower()
    skills = sorted({s for s in SKILLS if re.search(r"(?<!\w)" + re.escape(s) + r"(?!\w)", low)})
    words = re.findall(r"[a-zA-Z][a-zA-Z+#.-]{2,}", text)
    return {"skills": skills, "keywords": list(dict.fromkeys(w.lower() for w in words))}
