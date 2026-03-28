import requests

MOCK_API_URL = "http://mock-server:5000/api/customers"

def fetch_customers(page=1, limit=5):
    response = requests.get(
        MOCK_API_URL,
        params={"page": page, "limit": limit}
    )
    return response.json()