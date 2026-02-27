from locust import HttpUser, task, between
import secrets

class TableOrderUser(HttpUser):
    @task
    def cashier_page(self):
        with self.client.get("https://seagarden-uguisudani-dev.keisuu.net/SeaGardenUguisudani-Restaurant/console/cashier/1/orders", catch_response=True) as response:
            if response.status_code == 200:
                print("TEST SUCCESS")
                response.success()
            else:
                print("FAILED")
                response.failure(f"Failed: {response.status_code}")
