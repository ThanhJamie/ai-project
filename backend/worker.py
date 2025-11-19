import threading
import queue
import requests
import json
import os
import logging
import time
from db import db

logger = logging.getLogger(__name__)

# Configuration
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

SYSTEM_PROMPT = """
You are an expert code reviewer. Your task is to analyze the provided code diff and provide structured feedback.
You must output your response in strict JSON format.
The JSON structure should be:
{
    "comments": [
        {
            "line": <line_number_in_diff>,
            "type": "bug" | "security" | "style",
            "content": "<your_comment>"
        }
    ],
    "summary": "<brief_summary_of_changes>"
}
Do not include any text outside the JSON object.
"""

class ReviewWorker:
    def __init__(self):
        self.job_queue = queue.Queue()
        self.worker_thread = threading.Thread(target=self._process_queue, daemon=True)
        self.worker_thread.start()
        logger.info("ReviewWorker thread started")

    def submit_job(self, job_id: str, diff_text: str, model: str):
        """
        Adds a job to the processing queue.
        """
        self.job_queue.put({
            "job_id": job_id,
            "diff_text": diff_text,
            "model": model
        })
        logger.info(f"Job {job_id} added to queue")

    def _process_queue(self):
        """
        Continuously processes jobs from the queue one by one.
        """
        while True:
            job = self.job_queue.get()
            job_id = job["job_id"]
            diff_text = job["diff_text"]
            model = job["model"]

            try:
                logger.info(f"Processing job {job_id} with model {model}")
                db.update_job_status(job_id, "processing")

                start_time = time.time()
                # Call Ollama API
                result = self._call_ollama(diff_text, model)
                end_time = time.time()
                duration = end_time - start_time
                logger.info(f"Job {job_id} AI processing took {duration:.2f} seconds")
                
                # Parse and validate JSON (Basic check)
                try:
                    # Clean up potential markdown code blocks
                    cleaned_result = result.strip()
                    # Try to find JSON block using regex
                    import re
                    json_match = re.search(r"```json\s*(.*?)\s*```", cleaned_result, re.DOTALL)
                    if json_match:
                        cleaned_result = json_match.group(1)
                    else:
                        # If no code block, try to find the first { and last }
                        start_idx = cleaned_result.find('{')
                        end_idx = cleaned_result.rfind('}')
                        if start_idx != -1 and end_idx != -1:
                            cleaned_result = cleaned_result[start_idx:end_idx+1]

                    parsed_result = json.loads(cleaned_result)
                    db.update_job_status(job_id, "completed", result=parsed_result)
                    logger.info(f"Job {job_id} completed successfully")
                except json.JSONDecodeError:
                    logger.error(f"Job {job_id} failed: Invalid JSON output from LLM. Raw output: {result}")
                    # Attempt to recover or save raw output
                    db.update_job_status(job_id, "failed", error="Invalid JSON output from AI", result={"raw": result})

            except Exception as e:
                logger.error(f"Job {job_id} failed: {e}")
                db.update_job_status(job_id, "failed", error=str(e))
            finally:
                self.job_queue.task_done()

    def _call_ollama(self, diff_text: str, model: str) -> str:
        """
        Sends the prompt to Ollama and returns the response text.
        """
        prompt = f"Diff to analyze:\n\n{diff_text}"
        
        payload = {
            "model": model,
            "system": SYSTEM_PROMPT,
            "prompt": prompt,
            "stream": False,
            "format": "json" # Enforce JSON mode if supported by the model/Ollama version
        }

        try:
            response = requests.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=300)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "")
        except requests.RequestException as e:
            logger.error(f"Ollama API error: {e}")
            raise

# Global worker instance
worker = ReviewWorker()
