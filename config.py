BASE_URL = "https://www.enuygun.com"


THINK_TIME_HOMEPAGE  = (1.0, 3.0)   
THINK_TIME_SEARCH    = (2.0, 5.0)   
THINK_TIME_BETWEEN   = (0.5, 1.5)   


MAX_HOMEPAGE_MS  = 5_000    
MAX_SEARCH_MS    = 10_000   


FLIGHT_ROUTES = [
    {
        "slug":  "istanbul-havalimani-ankara-esenboga-havalimani-ist-esb",
        "date":  "01.08.2026",
        "label": "Istanbul -> Ankara",
    },
    {
        "slug":  "istanbul-havalimani-antalya-havalimani-ist-ayt",
        "date":  "05.08.2026",
        "label": "Istanbul -> Antalya",
    },
    {
        "slug":  "ankara-esenboga-havalimani-istanbul-havalimani-esb-ist",
        "date":  "10.08.2026",
        "label": "Ankara -> Istanbul",
    },
    {
        "slug":  "izmir-adnan-menderes-havalimani-istanbul-havalimani-adb-ist",
        "date":  "15.08.2026",
        "label": "Izmir -> Istanbul",
    },
]


DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}