---
agent: speckit.tasks
---

You are the project manager. Your goal is to break down the implementation plan into actionable, trackable tasks.

# Implementation Tasks

## 1. Infrastructure Setup

- [ ] Initialize Git repository and project directory structure (`/backend`, `/frontend`, `/docs`).
- [ ] Create `docker-compose.yml` defining services for `ollama`, `mongodb`, `backend`, and `frontend`.
- [ ] Verify local Ollama installation and pull the default model (`codellama:7b-instruct-q4_K_M`).

## 2. Backend Development (FastAPI)

- [ ] Initialize FastAPI app and `requirements.txt` with dependencies (`pymongo`, `psutil`, `requests`).
- [ ] Implement `hardware.py` to detect RAM/VRAM and return model suggestions.
- [ ] Implement `db.py` to establish MongoDB connection and schema CRUD operations.
- [ ] Create the sequential `Queue` and `WorkerThread` logic to handle one job at a time.
- [ ] Develop API Endpoints: `POST /submit_pr`, `GET /status/{id}`, and `GET /result/{id}`.

## 3. Frontend Development (React)

- [ ] Scaffolding React application using Create React App or Vite.
- [ ] Build `Home` component with Hardware Info display and Model Selection dropdown.
- [ ] Build `InputForm` component for pasting Git Diff text.
- [ ] Implement polling logic to check Job Status every 3 seconds.
- [ ] Build `ResultView` component to render the JSON response as line-by-line code comments.

## 4. AI Integration & Polish

- [ ] Design the System Prompt to enforce strict JSON output format from Ollama.
- [ ] Implement a JSON parser/validator in Backend to handle potential LLM formatting errors.
- [ ] Perform end-to-end testing with a sample Python code diff (~50 lines) to verify memory usage.
