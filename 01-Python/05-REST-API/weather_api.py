import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10
    )
    response.raise_for_status()
    print(response.status_code)
    users = response.json()
except requests.exceptions.RequestException as e:
    print("API Error:", e)
    users = []

