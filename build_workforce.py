import httpx

BASE_URL = "http://localhost:8001/api/v1"
API_KEY = "nf_fVQmNZSAXtG-rrmVSk9ZJfc3kAMmSLtLyyRq4iV8-0c"
HEADERS = {"X-API-Key": API_KEY, "Content-Type": "application/json"}

# Workforce
r = httpx.post(f"{BASE_URL}/workforces", json={"name": "Arabic Content Team", "runtime_mode": "navaia_code"}, headers=HEADERS)
print("Workforce status:", r.status_code)
wf_id = r.json()["id"]
print(f"Workforce ID: {wf_id}")

# Researcher
r = httpx.post(f"{BASE_URL}/agents", json={"workforce_id": wf_id, "name": "Researcher", "role": "research", "instructions": "Find and summarize key information about the given topic.", "model_provider": "openrouter", "model_name": "anthropic/claude-sonnet-4"}, headers=HEADERS)
print("Researcher:", r.status_code)
researcher_id = r.json()["id"]

# Writer
r = httpx.post(f"{BASE_URL}/agents", json={"workforce_id": wf_id, "name": "Arabic Writer", "role": "writer", "instructions": "Write a professional Arabic article based on the research findings.", "model_provider": "openrouter", "model_name": "anthropic/claude-sonnet-4"}, headers=HEADERS)
print("Writer:", r.status_code)
writer_id = r.json()["id"]

# Reviewer
r = httpx.post(f"{BASE_URL}/agents", json={"workforce_id": wf_id, "name": "Reviewer", "role": "reviewer", "instructions": "Review the Arabic content and provide a quality score and improvements.", "model_provider": "openrouter", "model_name": "anthropic/claude-sonnet-4"}, headers=HEADERS)
print("Reviewer:", r.status_code)
reviewer_id = r.json()["id"]

# Edges
r = httpx.post(f"{BASE_URL}/edges", json={"workforce_id": wf_id, "source_agent_id": researcher_id, "target_agent_id": writer_id}, headers=HEADERS)
print("Edge 1:", r.status_code, r.text)

r = httpx.post(f"{BASE_URL}/edges", json={"workforce_id": wf_id, "source_agent_id": writer_id, "target_agent_id": reviewer_id}, headers=HEADERS)
print("Edge 2:", r.status_code, r.text)

print(f"\nWorkforce ID: {wf_id}")