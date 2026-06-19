import httpx
import time

BASE_URL = "http://localhost:8001/api/v1"
API_KEY = "nf_fVQmNZSAXtG-rrmVSk9ZJfc3kAMmSLtLyyRq4iV8-0c"
HEADERS = {"X-API-Key": API_KEY, "Content-Type": "application/json"}
WORKFORCE_ID = "abea2bf3-0a21-4344-b5da-1d6757f73388"

# إنشاء task
r = httpx.post(
    f"{BASE_URL}/workforces/{WORKFORCE_ID}/tasks",
    json={"title": "Write an Arabic article about the impact of AI on Saudi businesses in 2025"},
    headers=HEADERS
)
print("Task status:", r.status_code)
task_id = r.json()["id"]
print(f"Task ID: {task_id}")

# انتظار النتيجة
print("Waiting for completion...")
for i in range(12):
    time.sleep(10)
    r2 = httpx.get(f"{BASE_URL}/tasks/{task_id}", headers=HEADERS)
    data = r2.json()
    status = data.get('status')
    print(f"Status: {status}")
    if status in ['completed', 'failed', 'done']:
        print("Result:", data.get('result'))
        break