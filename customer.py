# from locust import HttpUser, task, between
# import secrets


# class TableOrderUser(HttpUser):
#     host = "https://seagarden-uguisudani-dev.keisuu.net"
#     wait_time = between(1, 3)

#     @task
#     def access_table_order(self):
#         # random_session = secrets.token_hex(20)

#         response = self.client.get(
#             "/SeaGardenUguisudani-Restaurant/restaurant/1/table/101",
#             params={
#                 "session": "f397ad03ba4f9048655d0d7a8b95141a380db86f",
#                 "admin": "order_staff"
#             }
#         )

#         if response.status_code != 200:
#             response.failure("Failed to access table order")

from locust import HttpUser, task, between


class RestaurantUser(HttpUser):
    host = "https://seagarden-uguisudani-dev.keisuu.net"   
    wait_time = between(1, 3)

    @task(6)
    def customer_page(self):
        self.client.get(
            "/SeaGardenUguisudani-Restaurant/restaurant/1/table/101",
            params={
                "session": "f397ad03ba4f9048655d0d7a8b95141a380db86f",
                "admin": "order_staff"
            }
        )

    @task(3)
    def cashier_page(self):
        self.client.get("/SeaGardenUguisudani-Restaurant/console/cashier/1/orders")

    @task(1)
    def kitchen_page(self):
        self.client.get("/SeaGardenUguisudani-Restaurant/restaurant/1/kitchen")

