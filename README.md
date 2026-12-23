
# API Automation Testing using Python

## Project Overview

This project implements API automation testing using Python
and the Requests library. It follows the API Client design
pattern to organize reusable API methods separately from
test cases.

The framework supports GET, POST, PUT and DELETE HTTP
methods and uses Pytest to execute and validate API tests.

## Technologies Used

- Python
- Requests Library
- Pytest
- JSONPlaceholder API
- VS Code

## Project Structure

API_Automation/
│
├── api_client.py
├── test_api.py
├── requirements.txt
└── README.md

## API Methods Implemented

| Method | Description |
|--------|-------------|
| GET | Retrieve API data |
| POST | Create a new resource |
| PUT | Update an existing resource |
| DELETE | Delete a resource |

## Installation

### Step 1: Clone the repository

git clone <your-repository-url>

### Step 2: Navigate to the project folder

cd API_Automation

### Step 3: Install dependencies

pip install -r requirements.txt

## Execution

Run all test cases using Pytest:

pytest -v -s test_api.py

## Test Cases

1. GET Request: Retrieves post details and validates
   the response status code (200).

2. POST Request: Creates a new post and validates
   the response status code (201).

3. PUT Request: Updates an existing post and validates
   the response status code (200).

4. DELETE Request: Sends a delete request and validates
   the response status code (200).

## Expected Result

All four API test cases should pass when the API
is accessible and returns the expected responses.

## API Used

https://jsonplaceholder.typicode.com/

Note: JSONPlaceholder is a fake online REST API.
POST, PUT and DELETE operations are simulated and
do not permanently modify server data.

## Author

Padmapriya
B.Tech - Artificial Intelligence and Data Science
