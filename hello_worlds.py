import requests

response = requests.get("http://localhost:8000/api-view")
print(response.json())

response = requests.get(
    "http://localhost:8000/api-view/echo/",
    json={
        "message": "Hola Mundo from here"
        }
)
print(response.json())