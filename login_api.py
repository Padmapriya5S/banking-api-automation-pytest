import requests

url = "http://127.0.0.1:5001/api/login"

# --- TEST 1: VALID LOGIN ---
valid_payload = {
    "username": "rahul",
    "password": "rahul123"
}

response = requests.post(url, json=valid_payload)

print("Valid Login Status Code:", response.status_code)
print("Valid Login Response:", response.text)

if response.status_code == 200:
    data = response.json()
    
    assert data["message"] == "Login successful"
    assert data["token"] == "demo-token-123"
    print("VALID LOGIN TEST PASSED\n")
else:
    print("VALID LOGIN TEST FAILED\n")


# --- TEST 2: INVALID LOGIN (Negative Test) ---
invalid_payload = {
    "username": "rahul",
    "password": "wrongpassword"
}

bad_response = requests.post(url, json=invalid_payload)

print("Invalid Login Status Code:", bad_response.status_code)
print("Invalid Login Response:", bad_response.text)

if bad_response.status_code == 401:
    error_data = bad_response.json()
    
    assert error_data["message"] == "Invalid username or password"
    print("INVALID LOGIN TEST PASSED")
else:
    print("INVALID LOGIN TEST FAILED")
