from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def login(self):
        self.client.post("/api/users/login/", {
            "username": "teste@teste.com",
            "password": "teste"
        })