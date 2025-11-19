import requests
import time
import sys
import os

API_URL = "http://localhost:8000"

def test_e2e():
    print("Starting E2E Test...")
    
    # 1. Check health
    try:
        resp = requests.get(f"{API_URL}/health")
        if resp.status_code != 200:
            print("❌ Backend not healthy")
            return
        print("✅ Backend is reachable")
    except Exception as e:
        print(f"❌ Backend not reachable: {e}")
        print("👉 Please ensure the backend is running (docker compose up)")
        return

    # 2. Submit PR
    try:
        with open("test_diff.txt", "r") as f:
            diff_text = f.read()
    except FileNotFoundError:
        print("❌ test_diff.txt not found")
        return
    
    print("📤 Submitting PR...")
    try:
        resp = requests.post(f"{API_URL}/submit_pr", json={"diff_text": diff_text})
        if resp.status_code != 200:
            print(f"❌ Submission failed: {resp.text}")
            return
        
        job_id = resp.json()["job_id"]
        print(f"✅ Job submitted. ID: {job_id}")
    except Exception as e:
        print(f"❌ Submission error: {e}")
        return

    # 3. Poll status
    print("🔄 Polling status...")
    status = None
    while True:
        try:
            resp = requests.get(f"{API_URL}/status/{job_id}")
            data = resp.json()
            status = data["status"]
            print(f"   Status: {status}")
            
            if status in ["completed", "failed"]:
                break
            time.sleep(2)
        except Exception as e:
            print(f"❌ Polling error: {e}")
            break

    # 4. Get result
    if status == "completed":
        try:
            resp = requests.get(f"{API_URL}/result/{job_id}")
            result = resp.json()["result"]
            print("\n✅ Review Completed!")
            print("--------------------------------------------------")
            print(result)
            print("--------------------------------------------------")
        except Exception as e:
            print(f"❌ Error fetching result: {e}")
    else:
        print("❌ Review failed.")

if __name__ == "__main__":
    test_e2e()
