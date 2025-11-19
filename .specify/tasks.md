# Tasks: Privacy-Centric Code Review Assistant

## 1. Infrastructure Setup

- [x] Initialize Git repository and project directory structure (`/backend`, `/frontend`, `/docs`).
- [x] Create `docker-compose.yml` defining services for `ollama`, `mongodb`, `backend`, and `frontend`.
- [x] Verify local Ollama installation and pull the default model (`codellama:7b-instruct-q4_K_M`).

## 2. Backend Development (FastAPI)

- [x] Initialize FastAPI app and `requirements.txt` with dependencies (`pymongo`, `psutil`, `requests`).
- [x] Implement `hardware.py` to detect RAM/VRAM and return model suggestions.
- [x] Implement `db.py` to establish MongoDB connection and schema CRUD operations.
- [x] Create the sequential `Queue` and `WorkerThread` logic to handle one job at a time.
- [x] Develop API Endpoints: `POST /submit_pr`, `GET /status/{id}`, and `GET /result/{id}`.

## 3. Frontend Development (React)

- [x] Scaffolding React application using Create React App or Vite.
- [x] Build `Home` component with Hardware Info display and Model Selection dropdown.
- [x] Build `InputForm` component for pasting Git Diff text.
- [x] Implement polling logic to check Job Status every 3 seconds.
- [x] Build `ResultView` component to render the JSON response as line-by-line code comments.

## 4. AI Integration & Polish

- [x] Design the System Prompt to enforce strict JSON output format from Ollama.
- [x] Implement a JSON parser/validator in Backend to handle potential LLM formatting errors.
- [x] Perform end-to-end testing with a sample Python code diff (~50 lines) to verify memory usage.

# Completion

All tasks have been implemented. The project is ready for local deployment and testing.
