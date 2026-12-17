import requests


# Домашнее задание: requests
def test_pet_post():
    response = requests.post(
        "https://petstore.swagger.io/v2/pet",
        json={
            "id": 20001,
            "category": {
                "id": 1,
                "name": "dogs"
            },
            "name": "Rex",
            "photoUrls": [
                "http://photo.example.com"
            ],
            "tags": [
                {
                    "id": 0,
                    "name": "my tag"
                }
            ],
            "status": "available"
        },
        headers={"accept": "*/*"}
    )

    assert response.status_code == 200
    assert response.json()["id"] == 20001


def test_pet_get():
    response = requests.get(
        "https://petstore.swagger.io/v2/pet/20001",
        headers={"accept": "*/*"}
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Rex"


def test_pet_put():
    response = requests.put(
        "https://petstore.swagger.io/v2/pet",
        json={
            "id": 20001,
            "category": {
                "id": 1,
                "name": "dogs"
            },
            "name": "Rex Updated",
            "photoUrls": [
                "string"
            ],
            "tags": [
                {
                    "id": 0,
                    "name": "my tag"
                }
            ],
            "status": "sold"
        },
        headers={"accept": "*/*"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "sold"
    assert response.json()["name"] == "Rex Updated"


def test_pet_delete():
    response = requests.delete(
        "https://petstore.swagger.io/v2/pet/20001",
        headers={"accept": "*/*"}
    )
    assert response.status_code == 200

    check = requests.get(
        "https://petstore.swagger.io/v2/pet/20001",
        headers={"accept": "*/*"}
    )
    assert check.status_code == 404
