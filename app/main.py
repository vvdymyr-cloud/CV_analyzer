from fastapi import FastAPI, UploadFile, Form
from app.services.pdf_parser import extract_text_from_pdf
from app.services.llm_service import extract_skills, match_profile_to_job   

app = FastAPI(title="CV Analyzer")

@app.post("/analyze")
async def analyze_cv(file: UploadFile, job_description: str = Form(...)):
    text = await extract_text_from_pdf(file)
    profile = extract_skills(text)
    match = match_profile_to_job(profile, job_description)
    return {
        "profile": profile.model_dump(),
        "match": match.model_dump()
    }