from config import BASE_URL, DEFAULT_HEADERS, MAX_SEARCH_MS


class SearchPage:
    URL_TEMPLATE = BASE_URL + "/ucak-bileti/arama/{slug}/"

    def __init__(self, client):
        self.client = client

    def search(self, route: dict):
    
        url    = self._build_url(route)
        params = self._build_params(route)

        with self.client.get(
            url,
            params=params,
            headers=DEFAULT_HEADERS,
            # Locust raporunda rotayı isim olarak göster
            name=f"[2] Flight Search - {route['label']}",
            catch_response=True,
        ) as response:

            self._validate(response, route)

        return response

    # Private Helpers 

    def _build_url(self, route: dict) -> str:
        
        return self.URL_TEMPLATE.format(slug=route["slug"])

    def _build_params(self, route: dict) -> dict:
        
        return {
            "gidis":    route["date"],   # DD.MM.YYYY — enuygun bu formatı bekliyor
            "yetiskin": "1",
            "cocuk":    "0",
            "bebek":    "0",
            "sinif":    "ekonomi",
            "save":     "1",
        }

    def _validate(self, response, route: dict):
        
        # 5xx: sunucu hatası
        if response.status_code >= 500:
            response.failure(
                f"Search server error: HTTP {response.status_code} "
                f"for route {route['label']}"
            )
            return

        # Yavaş yanıt
        elapsed_ms = response.elapsed.total_seconds() * 1000
        if elapsed_ms > MAX_SEARCH_MS:
            response.failure(
                f"Search too slow: {elapsed_ms:.0f}ms "
                f"(limit: {MAX_SEARCH_MS}ms) "
                f"for route {route['label']}"
            )
            return

        # 200, 301, 302 hepsi başarılıdır
        if response.status_code in (200, 301, 302):
            response.success()
        else:
            response.failure(
                f"Search unexpected status: HTTP {response.status_code} "
                f"for route {route['label']}"
            )