import random

from locust import HttpUser, task, between, events

from config import FLIGHT_ROUTES, THINK_TIME_HOMEPAGE, THINK_TIME_SEARCH, THINK_TIME_BETWEEN
from pages.home_page import HomePage
from pages.search_page import SearchPage


class FlightSearchUser(HttpUser):

    wait_time = between(*THINK_TIME_BETWEEN)

    def on_start(self):
        
        self.home_page   = HomePage(self.client)
        self.search_page = SearchPage(self.client)

    @task
    def flight_search_flow(self):

        # Adım 1: Ana Sayfayı Aç
        self.home_page.open()

        # Kullanıcı ana sayfayı inceliyor (1-3 saniye)
        self._think(*THINK_TIME_HOMEPAGE)

        # Adım 2: Rastgele Bir Rota Seç ve Ara
        # Config'deki rotalar arasından rastgele seçim yapılır.
        route = random.choice(FLIGHT_ROUTES)
        self.search_page.search(route)

        # Kullanıcı sonuçları inceliyor (2-5 saniye)
        self._think(*THINK_TIME_SEARCH)

    # Private Helper

    def _think(self, min_seconds: float, max_seconds: float):
        
        import time
        duration = random.uniform(min_seconds, max_seconds)
        time.sleep(duration)



@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    print("\n" + "="*50)
    print("  Enuygun.com Flight Search Load Test Started")
    print(f"  Target: {environment.host}")
    print("="*50 + "\n")

@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    print("\n" + "="*50)
    print("  Test Completed")
    print("  Check the reports/ folder for results")
    print("="*50 + "\n")