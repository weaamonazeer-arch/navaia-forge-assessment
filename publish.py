import httpx

LOCAL_URL = "http://localhost:8001/api/v1"
CLOUD_URL = "https://fareegi.navaia.sa/api/v1"
LOCAL_KEY = "nf_fVQmNZSAXtG-rrmVSk9ZJfc3kAMmSLtLyyRq4iV8-0c"
CLOUD_KEY = "nf_8prYrl7y9X3EJQMMu-LJ9xcNjq-1SOYQ1K3JutQXmJQ"
WORKFORCE_ID = "abea2bf3-0a21-4344-b5da-1d6757f73388"
cloud_workforce_id = "0a5ac7ed-ec50-499e-9579-a3ec78ea70ae"

LOCAL_HEADERS = {"X-API-Key": LOCAL_KEY}
CLOUD_HEADERS = {"X-API-Key": CLOUD_KEY, "Content-Type": "application/json"}

# Export
print("Exporting workforce...")
r = httpx.get(
    f"{LOCAL_URL}/sync/export/{WORKFORCE_ID}",
    headers=LOCAL_HEADERS
)
print("Export status:", r.status_code)
bundle = r.json()

# Import
print("Importing to cloud...")
r2 = httpx.post(
    f"{CLOUD_URL}/sync/import",
    json=bundle,
    headers=CLOUD_HEADERS,
    timeout=30
)
print("Import status:", r2.status_code)

# تحديث الـ description بـ PUT
r_update = httpx.put(
    f"{CLOUD_URL}/workforces/{cloud_workforce_id}",
    json={
        "name": "Arabic Content Team",
        "description": "A 3-agent AI workforce for Arabic content creation consisting of Researcher, Writer, and Reviewer agents."
    },
    headers=CLOUD_HEADERS,
    timeout=30
)
print("Update status:", r_update.status_code)
print("Update response:", r_update.text)

# النشر
r3 = httpx.post(
    f"{CLOUD_URL}/workforces/{cloud_workforce_id}/publish",
    json={
        "tagline": "AI workforce for professional Arabic content creation",
        "category": "content",
        "price_cents": 0,
        "currency": "SAR"
    },
    headers=CLOUD_HEADERS,
    timeout=30
)
print("Publish status:", r3.status_code)
print("Publish response:", r3.text)