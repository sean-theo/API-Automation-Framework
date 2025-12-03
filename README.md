# API Automation Framework (Python + requests + pytest)

A modular API testing framework built using Python, requests, and pytest.  
Includes schema validation, parametrized tests, reusable fixtures, and structured test organization.

## Features
- GET and POST request validation
- JSON response schema validation
- Parametrized test execution
- Reusable fixtures for base URL
- Organized folder structure for utilities, schemas, and test data

## How to Run

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q

## Structure

APITesting/
├── tests/
├── utils/
├── schemas/
├── data/
├── conftest.py
└── requirements.txt