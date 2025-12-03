import requests

def test_get_users(base_url):
    response = requests.get(f"{base_url}/users")

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

