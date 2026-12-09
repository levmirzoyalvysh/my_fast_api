

from prometheus_client import Counter

FILM_ENDPOINT_REQUESTS = Counter(
    "film_endpoint_get_requests_total",
    "Количество обращений к эндпоинту фильма",
    ["endpoint"]
)