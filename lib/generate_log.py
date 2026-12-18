import requests
from datetime import datetime
import os


def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Log data must be a list.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")

    return filename
def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"   
    ]

    generate_log(log_data)
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
