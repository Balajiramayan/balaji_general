# Resume Analyzer – Setup

## 1. Create Virtual Environment
python -m venv venv
source venv/bin/activate       (Mac/Linux)
venv\Scripts\activate          (Windows)

## 2. Install Libraries
pip install -r requirements.txt

## 3. Add your GROQ API key
Create .env file:
GROQ_API_KEY=your_api_key

## 4. Start Backend
cd backend
uvicorn main:app --reload

## 5. Start Frontend
cd frontend
streamlit run app.py

## 6. Demo
1. Upload PDF or DOCX resume
2. Paste job description
3. Click “Analyze Resume”
4. View: Score, Decision, Mismatches, Suggestions
