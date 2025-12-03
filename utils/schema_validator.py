def validate_schema(json_data, schema: dict):
    for key, expected_type in schema.items():
        assert key in json_data, f"Missing key: {key}"
        assert isinstance(json_data[key], expected_type), f"{key} is not type {expected_type}"

