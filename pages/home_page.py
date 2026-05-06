from config import BASE_URL, DEFAULT_HEADERS, MAX_HOMEPAGE_MS


class HomePage:

    URL = BASE_URL + "/"

    def __init__(self, client):
        
        self.client = client

    def open(self):
       
        with self.client.get(
            self.URL,
            headers=DEFAULT_HEADERS,
            name="[1] Homepage",
            catch_response=True,
        ) as response:

            self._validate(response)

        return response

    def _validate(self, response):
        
        if response.status_code != 200:
            response.failure(
                f"Homepage failed: HTTP {response.status_code}"
            )
            return

        if response.elapsed.total_seconds() * 1000 > MAX_HOMEPAGE_MS:
            response.failure(
                f"Homepage too slow: {response.elapsed.total_seconds():.1f}s "
                f"(limit: {MAX_HOMEPAGE_MS / 1000}s)"
            )
            return

        
        if "enuygun" not in response.text.lower():
            response.failure("Homepage: unexpected content received")
            return

        response.success()
