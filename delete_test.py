
import requests

BASE_URL = "http://127.0.0.1:5001"

headers = {
    "Authorization": "Bearer demo-token-123"
}

# First, create a beneficiary
data = {
    "name": "Arun",
    "account_number": "1122334455"
}

create_response = requests.post(
    BASE_URL + "/api/beneficiaries",
    json=data,
    headers=headers
)

print("Create Status:", create_response.status_code)

# Get beneficiary ID
beneficiary_id = create_response.json()["id"]

# Delete beneficiary
response = requests.delete(
    BASE_URL + f"/api/beneficiaries/{beneficiary_id}",
    headers=headers
)

print("DELETE Status Code:", response.status_code)
print("Response:", response.json())

assert response.status_code == 200
