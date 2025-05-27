import pandas as pd


def build_dataframe(raw_items: list[dict]) -> pd.DataFrame:
    rows = []
    for item in raw_items:
        salary_from, salary_to, currency = _parse_salary(item.get("salary"))
        rows.append({
            "id": item.get("id"),
            "title": _normalize_title(item.get("name", "")),
            "city": (item.get("area") or {}).get("name"),
            "experience": (item.get("experience") or {}).get("name"),
            "salary_from": salary_from,
            "salary_to": salary_to,
            "currency": currency,
            "skills": [s["name"] for s in item.get("key_skills", []) if s.get("name")],
        })
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df = df.drop_duplicates(subset="id").reset_index(drop=True)
    df["salary_avg"] = df.apply(_average_salary, axis=1)
    return df


def _parse_salary(salary):
    if not salary:
        return None, None, None
    return salary.get("from"), salary.get("to"), salary.get("currency")


def _average_salary(row):
    values = [v for v in (row["salary_from"], row["salary_to"]) if v is not None]
    if not values:
        return None
    if row["currency"] and row["currency"] != "RUR":
        return None
    return sum(values) / len(values)


def _normalize_title(name: str) -> str:
    lowered = name.lower()
    if "data analyst" in lowered or "аналитик данных" in lowered:
        return "Data Analyst"
    if "data engineer" in lowered:
        return "Data Engineer"
    if "ml" in lowered or "machine learning" in lowered:
        return "ML Engineer"
    if "devops" in lowered:
        return "DevOps Engineer"
    if "backend" in lowered or "бэкенд" in lowered:
        return "Backend Developer"
    if "python" in lowered:
        return "Python Developer"
    return name.strip()
