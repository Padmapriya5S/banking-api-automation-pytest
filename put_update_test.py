
import requests

BASE_URL = "http://127.0.0.1:5001"

headers = {
    "Authorization": "Bearer demo-token-123"
}

# First, create a beneficiary
data = {
    "name": "Priya",
    "account_number": "1234567890"
}

create_response = requests.post(
    BASE_URL + "/api/beneficiaries",
    json=data,
    headers=headers
)

print("Create Status:", create_response.status_code)

# Get the newly created beneficiary ID
beneficiary_id = create_response.json()["id"]

# Update beneficiary details
updated_data = {
    "name": "Priya Sharma",
    "account_number": "9876543210"
}

response = requests.put(
    BASE_URL + f"/api/beneficiaries/{beneficiary_id}",
    json=updated_data,
    headers=headers
)

print("PUT Status Code:", response.status_code)
print("Response:", response.json())

assert response.status_code == 200
