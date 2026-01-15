from fastapi.testclient import TestClient
from web_app import app

client = TestClient(app)

def test_describe_person_success():
	response = client.post(
		"/describe",
		json={
			"name": "Brandon",
			"birth_year": 1987
		}
	)
	
	assert response.status_code == 200
	data = response.json()
	assert "description" in data
	assert "Brandon" in data["description"]
	
def test_describe_person_missing_field():
	response = client.post(
		"/describe",
		json={"name": "Brandon"}
	)
	
	assert response.status_code == 422
	
def test_describe_person_future_year():
	response = client.post(
		"/describe",
		json={
			"name": "Brandon",
			"birth_year": 3000
		}
	)
	
	assert response.status_code == 200