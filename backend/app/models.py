from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class JDModel(BaseModel):
    job_title: Optional[str] # job_title can either be of a specified type or None but mostly string.
    required_experience_years: Optional[int] # required_experience_years can either be of a specified type or None but mostly Integer.
    required_technical_skills: List[str]
    required_soft_skills: List[str]
    required_certifications: List[str]
    required_education: List[str]
    job_responsibilities: List[str]

class ResumeModel(BaseModel):
    candidate_name: Optional[str]
    total_experience_years: Optional[int]
    technical_skills: List[str]
    soft_skills: List[str]
    certifications: List[str]
    education: List[str]
    job_responsibilities: List[str]

class EvaluationResponse(BaseModel):
    analysis: Dict[str, Any]
    mismatch_analysis: Dict[str, Any]
    improvement_suggestions: List[str]
