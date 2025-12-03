import requests
from schemas.post_schema import expected_post_schema
from utils.schema_validator import validate_schema

def test_post_schema(base_url):
    response = requests.get(f"{base_url}/posts/1")

    assert response.status_code == 200

    json_data = response.json()

    validate_schema(json_data, expected_post_schema)

