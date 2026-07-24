import cProfile
import requests

def run():
    session = requests.Session()
    for _ in range(10):
        response = session.post(
            "http://127.0.0.1:8000/tickets/",
            json={"title": "Login issue", "priority": "high"}
        )
        assert response.status_code in (200, 201)

if __name__ == "__main__":
    cProfile.run("run()")
    

