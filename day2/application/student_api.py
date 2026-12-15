import requests

API_BASE_URL = "https://jsonplaceholder.typicode.com/users"


def get_user_details(user_id):
    """Fetch user details from the external JSONPlaceholder API."""
    try:
        response = requests.get(f"{API_BASE_URL}/{user_id}", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        print("Failed to fetch API details:", error)
        return None
