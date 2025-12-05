import json
import re # regular expressions
import os # read or write files and directories, manage file paths
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_json(text: str) -> str:
    # Handle ```json ... ``` blocks first
    text = re.sub(r"^```json\s*|```$", "", text, flags=re.MULTILINE).strip()
    # Find the outermost { ... }
    start = text.find("{")
    end = text.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError("No JSON found in LLM response")
    return text[start:end]

async def call_llm(prompt: str, model: str = "llama-3.3-70b-versatile") -> dict:
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=model,
        temperature=0.2,
        max_tokens=4096,
    )
    raw = chat_completion.choices[0].message.content
    clean = extract_json(raw)
    return json.loads(clean)

# Agents
async def parse_jd(jd_text: str) -> dict: # takes string as input and returns a dictionary.
    from .prompts import JD_PARSER_PROMPT
    prompt = JD_PARSER_PROMPT.replace("{job_description_text}", jd_text)
    return await call_llm(prompt)

async def parse_resume(resume_text: str) -> dict:
    from .prompts import RESUME_PARSER_PROMPT
    prompt = RESUME_PARSER_PROMPT.replace("{resume_text}", resume_text)
    return await call_llm(prompt)

async def evaluate(jd_json: dict, resume_json: dict) -> dict:
    from .prompts import EVALUATION_PROMPT
    prompt = EVALUATION_PROMPT \
        .replace("{jd_json}", json.dumps(jd_json, ensure_ascii=False)) \
        .replace("{resume_json}", json.dumps(resume_json, ensure_ascii=False))
    return await call_llm(prompt, model="llama-3.3-70b-versatile")