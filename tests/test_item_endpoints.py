from fastapi.testclient import TestClient

from src.presentation.app import app

client = TestClient(app)

def test_create_item():
    response = client.post("/items",json= {
        "name": "chair",
        "description": "the chair is fine",
        "price": 20
    })

    assert response.status_code == 201

    assert response.json()["name"] == "chair"
    assert response.json()["description"] == "the chair is fine"
    assert response.json()["price"] == 20
    

def test_get_items():
    response =client.get("/items")
    
   
    assert response.status_code == 200
    assert isinstance(response.json(),list)
    

def test_get_item_by_id():
    create_response = client.post("/items", json= {
        "name": "chair",
        "description": "the chair is fine",
        "price": 20
    })
    
    item_id = create_response.json()["id"]

    response = client.get(f"/items/{item_id}")
    
    assert response.status_code == 200

    assert response.json()["name"] == "chair"
    assert response.json()["description"] == "the chair is fine"
    assert response.json()["price"] == 20

def test_get_item_by_id_not_found():
    response = client.get("/items/999")
    assert response.status_code == 404    