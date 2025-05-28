from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from vacancy_dashboard import analysis

plt.rcParams["figure.autolayout"] = True
plt.rcParams["axes.grid"] = True
plt.rcParams["grid.alpha"] = 0.3


def render_all(df, output_dir: str) -> dict:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = {
        "skills": _skills_chart(df, out / "skills.png"),
        "salary_title": _salary_title_chart(df, out / "salary_by_title.png"),
        "experience": _experience_chart(df, out / "salary_by_experience.png"),
        "cities": _cities_chart(df, out / "cities.png"),
    }
    return paths


def _skills_chart(df, path):
    data = analysis.skill_demand(df)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(data["skill"][::-1], data["count"][::-1], color="#3b7dd8")
    ax.set_title("Востребованность навыков")
    ax.set_xlabel("Число вакансий")
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return str(path)


def _salary_title_chart(df, path):
    data = analysis.median_salary_by_title(df)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(data["title"], data["median_salary"], color="#2ca089")
    ax.set_title("Медианная зарплата по ролям")
    ax.set_ylabel("Зарплата, руб")
    ax.tick_params(axis="x", rotation=30)
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return str(path)


def _experience_chart(df, path):
    data = analysis.salary_by_experience(df)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(data["experience"], data["median_salary"], marker="o", color="#d8733b")
    ax.set_title("Медианная зарплата по опыту")
    ax.set_ylabel("Зарплата, руб")
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return str(path)


def _cities_chart(df, path):
    data = analysis.vacancies_by_city(df)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(data["city"], data["count"], color="#8a5cd8")
    ax.set_title("Вакансии по городам")
    ax.set_ylabel("Число вакансий")
    ax.tick_params(axis="x", rotation=30)
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return str(path)
