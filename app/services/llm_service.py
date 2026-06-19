from anthropic import Anthropic
from app.models import ExtractedProfile, MatchResult
import json

client = Anthropic() # ключ береться з ANTHROPIC_API_KEY у .env


def extract_skills(text: str) -> ExtractedProfile:


    response = client.messages.create(
        model="claude-aonnet-4-6",
        max_tokens=1024,
        messages=[{
            "content": f"""Витягни з цього резюме навички, досвід та освіту.
Поверни ТІЛЬКИ валідний JSON без жодного додаткового тексту, у форматі:
{{"skills": [{{"name": "...", "category": "..."}}], "years_of_experience": число, "education": "...", "summary": "..."}}

Резюме:
{text}"""
        }]
    
    )
    raw = response.content[0].text
    data = json.loads(raw)
    return ExtractedProfile(**data)


def match_profile_to_job(profile: ExtractedProfile, job_description: str) -> MatchResult:
    skills_list = [s.name for s in profile.skills]
    response = client.messages.create(
        model="claude-aonnet-4-6",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"""Навички кандидата: {skills_list}
Опис вакансії: {job_description}

Оціни відповідність кандидата вакансії. Поверни ТІЛЬКИ JSON:
{{"match_percentage": число від 0 до 100, "matched_skills": [...], "missing_skills": [...], "recommendation": "коротка рекомендація"}}"""
        }]
    )
    
    raw = response.content[0].text
    data = json.loads(raw)
    return MatchResult(**data)