# Privacy-Centric Code Review Assistant

A local-first, privacy-focused code review assistant powered by Ollama and local LLMs.

## 🚀 Getting Started

### Prerequisites

- Docker & Docker Compose
- Ollama (installed locally)
- Node.js & npm
- Python 3.10+

### Running with Docker Compose (Recommended)

1.  **Start the services**:

    ```bash
    docker compose up --build
    ```

2.  **Access the application**:
    - Frontend: [http://localhost:3000](http://localhost:3000)
    - Backend API: [http://localhost:8000](http://localhost:8000)
    - API Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)

### Local Development

#### Backend

1.  Navigate to `backend/`:
    ```bash
    cd backend
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the server:
    ```bash
    uvicorn main:app --reload
    ```

#### Frontend

1.  Navigate to `frontend/`:
    ```bash
    cd frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Run the dev server:
    ```bash
    npm run dev
    ```

## 🧪 Testing

Run the end-to-end test script to verify the backend and AI integration:

```bash
python test_e2e.py
```

## 🏗 Architecture

- **Frontend**: React (Vite) + TypeScript
- **Backend**: FastAPI (Python)
- **Database**: MongoDB
- **AI Engine**: Ollama (Local LLM)
- **Queue**: Python `queue.Queue` (In-memory sequential processing)
