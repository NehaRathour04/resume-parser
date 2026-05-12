# ResumeX — Resume Parser

Upload a digital PDF resume, extract structured data using pdfplumber + LLaMA 3.1 via Groq.



## Stack
- **Backend**: FastAPI + pdfplumber + Groq (LLaMA 3.1)
- **Frontend**: Plain HTML + CSS + Vanilla JS

---

## Requirements
- Python 3.8+
- A free Groq API key

---

## Setup (Windows)

### 1. Install Python
Download from **python.org/downloads**
During install, check ✅ "Add Python to PATH"

Verify:
```cmd
python --version
```

### 2. Clone or download the project
```cmd
git clone https://github.com/yourusername/resume-parser.git
cd resume-parser
```

### 3. Set up virtual environment
```cmd
cd backend
python -m venv venv
venv\Scripts\activate
```
You will see `(venv)` in your terminal.

### 4. Install dependencies
```cmd
pip install -r requirements.txt
```

That installs:
- `fastapi` — web framework
- `uvicorn` — server to run FastAPI
- `python-multipart` — handles file uploads
- `pdfplumber` — extracts text from PDFs
- `groq` — free LLaMA 3.1 API

### 5. Get free Groq API key
1. Go to **console.groq.com**
2. Sign up (free)
3. Create an API key
4. Set it in your terminal:

```cmd
set GROQ_API_KEY=your_key_here
```

> Tip: To set it permanently, add it via Environment Variables in Windows settings so you don't have to set it every time.

### 6. Run the backend
```cmd
uvicorn main:app --reload --port 8000
```

You should see:
```
INFO: Uvicorn running on http://0.0.0.0:8000
```

### 7. Open the frontend
Double-click `frontend/index.html` in File Explorer — opens in your browser. Done!

---

## How it works

```
1. User drops a PDF on the frontend
         ↓
2. JS sends it to FastAPI via POST /parse
         ↓
3. main.py validates — is it a PDF? under 10MB?
         ↓
4. extractor.py opens it with pdfplumber
   → loops through every page
   → joins all text into one big string
         ↓
5. parser.py sends that text to Groq (LLaMA 3.1 8B)
   → LLM reads it like a human would
   → returns structured JSON regardless of resume template
         ↓
6. JSON sent back to frontend
         ↓
7. index.html renders it — profile card, skills,
   experience timeline, education, projects, etc.
         ↓
8. User can download the parsed data as JSON
```

## Supported file type
- `.pdf` — digital PDF only (created in Word, Canva, Google Docs, etc.)

> Note: Scanned PDFs (printed and photographed/scanned) are not supported as they contain no readable text.

## API Endpoint

**POST** `/parse`
- Body: `multipart/form-data` with `file` field
- Returns: JSON with name, email, phone, skills, experience, education, projects, etc.

## Free tier limits
- Groq: 14,400 requests/day, 30 req/min

## File structure
```
resume-parser/
├── backend/
│   ├── main.py            # FastAPI routes
│   ├── extractor.py       # pdfplumber → raw text
│   ├── parser.py          # text → JSON via Groq LLaMA
│   └── requirements.txt   # Python dependencies
└── frontend/
    └── index.html         # full UI in one file
```

## Common issues on Windows

| Problem | Fix |
|---|---|
| `python not found` | Reinstall Python and check "Add to PATH" |
| `venv\Scripts\activate` blocked | Run `Set-ExecutionPolicy RemoteSigned` in PowerShell as admin |
| `GROQ_API_KEY not set` | Run `set GROQ_API_KEY=your_key` before starting server |
| Port 8000 in use | Use `--port 8001` and update `API` in `index.html` line 1 |