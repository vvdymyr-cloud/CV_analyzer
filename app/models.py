from pydantic import BaseModel
from typing import List


class Skill(BaseModel):
    name: str
    category: str # technical, soft, tool, language
    
class ExtractedProfile(BaseModel):
    skills: List[Skill]
    years_of_experience: float | None=None
    education: str | None=None
    summary: str
    
class MatchResult(BaseModel):
    match_percentage: int
    matched_skills: List[str]
    missing_skills: List[str]
    recomendation: str
    