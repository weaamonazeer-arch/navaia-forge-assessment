from navaia_forge import NavaiaForgeClient
import httpx

client = NavaiaForgeClient(base_url="http://localhost:8001")

# تسجيل حساب جديد
pair = client.auth.register(
    name="Weaam Nazeer",
    email="weaamonazeer@gmail.com",
    password="MyPassword123"
)

print("Access token:", pair.access_token[:50])

# إنشاء API key
response = httpx.post(
    "http://localhost:8001/api/v1/auth/keys",
    json={"name": "navaia-forge-key"},
    headers={"Authorization": f"Bearer {pair.access_token}"}
)

print("Status:", response.status_code)
print("Response:", response.text)