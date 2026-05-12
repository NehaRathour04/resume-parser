import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a precise resume data extractor.
Given raw resume text, extract structured data and return ONLY valid JSON — no markdown, no explanation, no code blocks.

Return this exact structure:
{
  "name": "Full Name",
  "title": "Current or most recent job title",
  "email": "email@example.com",
  "phone": "+1234567890",
  "location": "City, Country",
  "linkedin": "linkedin URL or null",
  "github": "github URL or null",
  "summary": "Professional summary paragraph or null",
  "skills": ["skill1", "skill2"],
  "experience": [
    {
      "company": "Company Name",
      "role": "Job Title",
      "duration": "Jan 2020 – Mar 2023",
      "description": "Key responsibilities and achievements"
    }
  ],
  "education": [
    {
      "institution": "University Name",
      "degree": "B.Sc Computer Science",
      "year": "2019"
    }
  ],
  "certifications": ["cert1", "cert2"],
  "languages": ["English", "Hindi"],
  "projects": [
    {
      "name": "Project Name",
      "description": "Short description",
      "tech": ["React", "Python"]
    }
  ]
}

Rules:
- Use null for missing fields, never omit keys
- skills must be individual items, not comma-separated strings
- certifications and languages are arrays, can be empty []
- projects can be empty []
- Return ONLY the JSON object, nothing else
"""

def parse_resume(raw_text: str) -> dict:
    trimmed = raw_text[:6000]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Extract resume data from this text:\n\n{trimmed}"}
        ],
        temperature=0.1,
        max_tokens=2000,
    )

    raw_output = response.choices[0].message.content.strip()

    raw_output = re.sub(r"^```(?:json)?", "", raw_output).strip()
    raw_output = re.sub(r"```$", "", raw_output).strip()

    try:
        data = json.loads(raw_output)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", raw_output, re.DOTALL)
        if match:
            data = json.loads(match.group())
        else:
            raise ValueError(f"LLM returned non-JSON output: {raw_output[:300]}")

    return data