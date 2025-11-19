from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import logging
import requests

from db import db
from worker import worker
from hardware import get_system_resources, suggest_model

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Privacy-Centric Code Review Assistant")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB connection on startup
@app.on_event("startup")
def startup_db_client():
    db.connect()

class PRSubmission(BaseModel):
    diff_text: Optional[str] = None
    pr_url: Optional[str] = None
    model: Optional[str] = None

@app.get("/")
async def root():
    return {"message": "Privacy-Centric Code Review Assistant API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/hardware")
async def get_hardware_info():
    """
    Returns system hardware info and suggested model.
    """
    resources = get_system_resources()
    suggestion = suggest_model(resources)
    return {
        "resources": resources,
        "suggested_model": suggestion
    }

@app.post("/submit_pr")
async def submit_pr(submission: PRSubmission):
    """
    Submits a PR diff for review.
    """
    diff_text = submission.diff_text

    if submission.pr_url:
        # Basic support for GitHub PR URLs (e.g., https://github.com/owner/repo/pull/123)
        # Appending .diff to the URL gets the raw diff
        try:
            diff_url = submission.pr_url
            if not diff_url.endswith(".diff"):
                diff_url = f"{submission.pr_url}.diff"
            
            response = requests.get(diff_url)
            if response.status_code == 200:
                diff_text = response.text
            else:
                raise HTTPException(status_code=400, detail="Failed to fetch diff from URL")
        except Exception as e:
            logger.error(f"Error fetching PR diff: {e}")
            raise HTTPException(status_code=400, detail=f"Error fetching PR diff: {str(e)}")

    if not diff_text or not diff_text.strip():
        raise HTTPException(status_code=400, detail="Diff text cannot be empty")

    # Determine model to use
    model = submission.model
    if not model:
        resources = get_system_resources()
        model = suggest_model(resources)

    # Create job in DB
    try:
        job_id = db.create_review_job(diff_text, model)
        
        # Submit to worker queue
        worker.submit_job(job_id, diff_text, model)
        
        return {"job_id": job_id, "status": "queued", "model_used": model}
    except Exception as e:
        logger.error(f"Failed to submit PR: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/status/{job_id}")
async def get_status(job_id: str):
    """
    Checks the status of a review job.
    """
    job = db.get_review_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return {
        "job_id": str(job["_id"]),
        "status": job["status"],
        "created_at": job["created_at"],
        "updated_at": job.get("updated_at")
    }

@app.get("/result/{job_id}")
async def get_result(job_id: str):
    """
    Retrieves the result of a completed review job.
    """
    job = db.get_review_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if job["status"] != "completed":
        return {
            "job_id": str(job["_id"]),
            "status": job["status"],
            "message": "Review not yet completed"
        }
        
    return {
        "job_id": str(job["_id"]),
        "status": job["status"],
        "result": job.get("result"),
        "error": job.get("error")
    }

