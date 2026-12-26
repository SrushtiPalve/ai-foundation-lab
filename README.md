# AI Foundations Lab

Hands-on practice in applied AI for data and analytics: calling LLM APIs reliably,
structuring model output, and building toward agentic workflows over data.

I'm a data analyst moving into data science and agentic AI. This repo is my
learning log, and each topic is a small, runnable project.

## Projects

| Folder | What it covers | Status |
|---|---|---|
| [Agentic_Intro](Agentic_Intro/) | Calling the Gemini API with retry logic (exponential backoff and jitter) | Done |
| *(more coming: FAISS vector search, Pydantic validation, LangChain, agent basics)* | | In progress |

## Tech used

Python, Google Gemini API, python-dotenv, Git/GitHub, WSL (Ubuntu), VS Code.
Upcoming: FAISS, LangChain, Pydantic.

## Setup

```bash
git clone https://github.com/SrushtiPalve/ai-foundation-lab.git
cd ai-foundation-lab
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Each project that needs an API key reads it from a `.env` file. Copy the example
and add your own key (get one from Google AI Studio):

```bash
cp Agentic_Intro/.env.example Agentic_Intro/.env
```

## Notes

- `.env` files are git-ignored, so no secrets are stored in this repo.
- Some files in the root folder are earlier practice scripts. I'm reorganizing
  them into topic folders over time.

## About me

Srushti Palve |