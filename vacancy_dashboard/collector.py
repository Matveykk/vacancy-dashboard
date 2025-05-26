import time

import requests

API_URL = "https://api.hh.ru/vacancies"
DEFAULT_HEADERS = {"User-Agent": "vacancy-dashboard/1.0"}


class CollectorError(Exception):
    pass


def collect_vacancies(query: str, area: int = 1, max_pages: int = 20, per_page: int = 100) -> list[dict]:
    items = []
    for page in range(max_pages):
        payload = _fetch_page(query, area, page, per_page)
        items.extend(payload.get("items", []))
        if page >= payload.get("pages", 1) - 1:
            break
        time.sleep(0.2)
    return items


def _fetch_page(query: str, area: int, page: int, per_page: int) -> dict:
    params = {"text": query, "area": area, "page": page, "per_page": per_page}
    try:
        response = requests.get(API_URL, params=params, headers=DEFAULT_HEADERS, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        raise CollectorError(f"failed to fetch page {page}: {exc}") from exc
