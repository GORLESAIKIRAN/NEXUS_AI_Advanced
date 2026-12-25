# NEXUS AI — Advanced local personal assistant
AI & ML internship portfolio project. Proposed implementation, not a project certified by the internship certificate.

## Windows quick start (beginner)
1. Extract the ZIP fully. Install Python 3.11 or 3.12 from https://www.python.org/downloads/ (enable Add Python to PATH).
2. Install Ollama from https://ollama.com/download/windows. Open Ollama from Start.
3. Open Command Prompt and run `ollama pull qwen2.5:3b`. This downloads model weights (roughly 2 GB; exact size varies). No paid API key. A computer with 8 GB RAM may work; 16 GB is preferable. CPU inference may be slow. Initial installs require internet.
4. Double-click `setup_windows.bat` inside the extracted folder. It installs Python dependencies into .venv.
5. Double-click `start_windows.bat`. Keep that terminal open. Open http://127.0.0.1:8000 in Chrome or Edge.
6. Look for Model ready. Ask `Explain machine learning in simple Telugu`. First response may be slow.
7. To stop, press Ctrl+C in the terminal. Restart with start_windows.bat; your data persists.

## macOS/Linux or manual setup
Install Python and Ollama for your OS (https://ollama.com/download), then `ollama pull qwen2.5:3b`. Start Ollama (if necessary `ollama serve` in another terminal).
```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```
Windows manual alternative: use `py -3 -m venv .venv` and `.venv\Scripts\python.exe -m pip install -r requirements.txt`, then `.venv\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8000`.

## Features and demo
- Auto router selects one of seven specialized prompt-based agents (General, Study, Coding, Document, Email, Research, Planner). Select manually to override.
- Chat uses an actual locally installed LLM, not canned answers. Conversation history persists.
- Type `Add task: Finish internship report`; open Tasks & approvals, approve, complete or delete. Direct task creation and due dates also work without model.
- Save a preference in Personal memory, e.g. `I prefer Telugu explanations`. Relevant saved notes are included in subsequent prompts; delete when desired.
- Upload a text-based PDF, DOCX, TXT, MD or CSV under Documents. Click Ask or select Document agent and ask a question. Retrieval uses overlapping text chunks and cosine similarity over word counts; this is lexical RAG, not an embedding database. Sources use filename and chunk number. PDF extraction limited to first 100 pages, stored text to 250,000 characters. Scanned PDF OCR and DOCX tables are not supported.
- Draft emails, research plans, code and study material via the relevant agent. No live email sending, live web browsing or arbitrary computer actions.
- Voice input and speech output use browser capabilities; voice input may require internet and transmit audio to the browser provider, and requires consent. Telugu availability varies by browser/OS.
- Due dates are stored, not scheduled notifications. No autonomous background execution.

## Architecture
Browser (HTML/CSS/JS) -> FastAPI -> intent router -> specialized agent -> Ollama local HTTP API -> response. SQLite stores messages, tasks, memories, documents and pending approvals. The Document agent retrieves relevant chunks before calling the model. Task commands use a separate deterministic action path with approval; model outputs cannot invoke tools directly. This is a single-user educational prototype, not a production multi-agent autonomous service.

## Troubleshooting
- Model offline: open Ollama, run `ollama list` and `ollama pull qwen2.5:3b`. Refresh Settings. Ollama listens on 127.0.0.1:11434.
- Low RAM: pull `qwen2.5:1.5b` and set `NEXUS_MODEL` before starting (Windows CMD: `set NEXUS_MODEL=qwen2.5:1.5b`; Linux/macOS: `export NEXUS_MODEL=qwen2.5:1.5b`). Smaller models have lower quality.
- Port occupied: use `--port 8001` instead and visit that port.
- Python not recognized: reinstall Python with launcher/PATH enabled.
- Model timeout: retry with shorter prompts or a smaller model.
- No API key necessary. Model weights are not bundled. Check model license before redistribution or commercial use.

## Privacy and limitations
Loopback-only, single user, no login. Mutation requests require a session token; this is not production authentication. SQLite is unencrypted; avoid sensitive data. Do not expose server externally. The model can hallucinate; verify answers and citations. Uploaded text and memories are untrusted input; prompt instructions are not a complete prompt-injection defense. No model-generated actions execute automatically. Deleting a memory/document does not remove its copies from prior chat history. Clear history separately. For a full local reset stop the app and delete data/nexus.db (irreversible). Back up the database only when app is stopped.

## Files
- app.py: backend, DB schema, agent routing, retrieval, Ollama integration
- static/: frontend HTML/CSS/JS
- requirements.txt: dependencies
- setup_windows.bat, start_windows.bat: beginner launch scripts
- tests/: automated backend integration tests; run `python -m unittest discover -s tests -v` after setup (install httpx first with `python -m pip install httpx`)
- sample_document.txt: example for document Q&A

## Future extensions
Embedding retrieval, learned intent classifier, multi-step agent planning, authenticated email/calendar connectors, local speech recognition, encrypted memory, background reminders, multi-user authentication and a mobile client. Evaluate routing accuracy, retrieval recall, grounded answer quality, latency and approval safety on a labeled dataset before making research claims.
