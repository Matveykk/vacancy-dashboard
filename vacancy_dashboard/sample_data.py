import random

TITLES = [
    "Python Developer", "Backend Developer", "Data Analyst",
    "Data Engineer", "ML Engineer", "DevOps Engineer",
]
SKILLS = [
    "Python", "SQL", "Django", "FastAPI", "PostgreSQL", "Docker",
    "Git", "Linux", "pandas", "REST API", "Redis", "Kubernetes",
    "Airflow", "Kafka", "AWS", "CI/CD", "pytest", "Celery",
]
CITIES = ["Москва", "Санкт-Петербург", "Новосибирск", "Екатеринбург", "Казань"]


def generate_sample(n: int = 400, seed: int = 42) -> list[dict]:
    rng = random.Random(seed)
    items = []
    for i in range(n):
        base = rng.randint(80, 320) * 1000
        has_salary = rng.random() > 0.25
        skills = rng.sample(SKILLS, rng.randint(3, 8))
        salary_from = base if has_salary else None
        salary_to = base + rng.randint(20, 120) * 1000 if has_salary else None
        items.append({
            "id": str(1000 + i),
            "name": rng.choice(TITLES),
            "area": {"name": rng.choice(CITIES)},
            "salary": None if not has_salary else {
                "from": salary_from,
                "to": salary_to,
                "currency": "RUR",
            },
            "key_skills": [{"name": s} for s in skills],
            "experience": {"name": rng.choice(["Нет опыта", "1-3 года", "3-6 лет"])},
        })
    return items
