# backend/main.py
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from .agents import call_llm
from .parser import extract_text
from .models import EvaluationResponse
from .prompts import EVALUATION_PROMPT  # ← our new universal strict prompt

app = FastAPI(title="Resume Analyzer")

# Allow Streamlit frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze", response_model=EvaluationResponse)
async def analyze_resume(
    resume_file: UploadFile = File(..., description="PDF or DOCX resume"),
    job_description_text: str = Form(..., description="Full job description text")
):
    # Basic validation
    if not resume_file.filename:
        raise HTTPException(status_code=400, detail="No resume file uploaded")

    allowed_types = {".pdf", ".docx", ".doc"}
    file_ext = "." + resume_file.filename.lower().split(".")[-1]
    if file_ext not in allowed_types:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are allowed")

    try:
        # 1. Extract raw text from resume
        resume_text = await extract_text(resume_file)

        if not resume_text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from resume")

        # 2. Build the strict universal prompt
        prompt = EVALUATION_PROMPT \
            .replace("{job_description_full_text}", job_description_text) \
            .replace("{resume_full_text}", resume_text)

        # 3. Call Groq with low temperature = consistent & strict
        raw_result = await call_llm(prompt, model="llama-3.3-70b-versatile")

        # raw_result is already a dict because of the robust JSON extraction in agents.py
        return EvaluationResponse(**raw_result)

    except Exception as e:
        import traceback
        print("Analysis failed:", str(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# Run with: uvicorn backend.main:app --reload
if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)