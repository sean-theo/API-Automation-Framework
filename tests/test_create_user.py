import requests

def test_create_user(base_url):
    payload = {
        "name": "Sean",
        "job": "QA Automation Engineer"
    }

    response = requests.post(f"{base_url}/users", json=payload)

    assert response.status_code in [200, 201]
    json_data = response.json()

    assert json_data["name"] == payload["name"]
    assert json_data["job"] == payload["job"]
