from locust import HttpUser, task, between
import secrets


class TableOrderUser(HttpUser):
    host = "https://seagarden-uguisudani-dev.keisuu.net"
    wait_time = between(1, 3)

    @task
    def access_table_order(self):
        random_session = secrets.token_hex(20)

        response = self.client.get(
            "/SeaGardenUguisudani-Restaurant/table_order/1",
            params={
                "session": random_session,
                "admin": "order_staff"
            }
        )

        if response.status_code != 200:
            response.failure("Failed to access table order")
