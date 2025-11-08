# Module 3 — Build a Generative AI Application with LangChain (IBM watsonx.ai)

This repository is a **local reproduction** of Coursera’s *Develop Generative AI Applications: Getting Started* — **Module 3**.  
I re-implemented the module locally to verify I can reproduce the concepts in a typical environment outside the hosted IDE.

---

## 🚀 What this includes

- **Flask** web app with a `/generate` endpoint  
- **LangChain** chains targeting **IBM watsonx.ai** chat models  
- Prompt templates for **Granite**, **Llama 3**, and **Mixtral**  
- Pydantic-validated JSON output (via `JsonOutputParser`)  
- Windows-friendly **Conda** environment file and **Makefile** for reproducibility  

---

## 🧱 Project Layout

```
.
├─ app.py                # Flask entrypoint (routes / and /generate)
├─ model.py              # LangChain + watsonx wiring (ChatWatsonx)
├─ config.py             # Parameters, credentials, model IDs, project id
├─ capital.py            # Small CLI test against ModelInference
├─ llm_test.py           # Sanity runner calling all three helpers
├─ templates/index.html  # UI (assumed provided)
├─ static/               # CSS/JS (assumed provided)
├─ environment.yml       # Conda environment for Windows
├─ Makefile              # Setup & run targets (Windows-friendly)
├─ .env                  # Secrets (gitignored)
└─ .gitignore
```

---

## ⚙️ Requirements

- Windows (PowerShell) with **Conda/Miniconda** installed  
- IBM watsonx.ai credentials (API key + regional URL)  
- An existing **watsonx.ai Project ID**

---

## 🧩 Setup

### 1️⃣ Create `.env`

> This file is already in `.gitignore`, and must **not** be committed.

```bash
WATSONX_APIKEY=your_api_key
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_PROJECT_ID=module3-build-gen-ai-apps
```

### 2️⃣ Create the environment and run

```powershell
make env
make run
```

This will:

- Create or update the Conda environment  
- Run Flask via `conda run` without requiring manual activation  

---

## 💡 Usage

Open your browser at:  
👉 **http://127.0.0.1:5000/**

The frontend will POST requests to `/generate` like:

```json
{
  "message": "Hello there",
  "model": "granite"
}
```

Expected JSON response (parsed via Pydantic schema):

```json
{
  "summary": "...",
  "sentiment": "...",
  "catergory": "...",
  "response": "...",
  "duration": 0.123
}
```

---

## 📝 Notes

- **Do not commit `.env`** — API keys must remain local.  
- `project_id` is intentionally *not part of credentials*; it’s passed separately to bind calls to the correct workspace.  
- Prompts are minimally adapted for each model family but kept simple to match the Coursera course intent.  

---

## 📚 License

Educational use only.
