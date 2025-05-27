from collections import Counter

import pandas as pd


def skill_demand(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    counter = Counter()
    for skills in df["skills"]:
        counter.update(skills)
    common = counter.most_common(top_n)
    return pd.DataFrame(common, columns=["skill", "count"])


def median_salary_by_title(df: pd.DataFrame) -> pd.DataFrame:
    subset = df.dropna(subset=["salary_avg"])
    grouped = (
        subset.groupby("title")["salary_avg"]
        .median()
        .sort_values(ascending=False)
        .reset_index()
    )
    grouped.columns = ["title", "median_salary"]
    return grouped


def salary_by_experience(df: pd.DataFrame) -> pd.DataFrame:
    order = ["Нет опыта", "1-3 года", "3-6 лет", "Более 6 лет"]
    subset = df.dropna(subset=["salary_avg"])
    grouped = subset.groupby("experience")["salary_avg"].median().reset_index()
    grouped.columns = ["experience", "median_salary"]
    grouped["order"] = grouped["experience"].apply(lambda x: order.index(x) if x in order else len(order))
    return grouped.sort_values("order").drop(columns="order").reset_index(drop=True)


def vacancies_by_city(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    counts = df["city"].value_counts().head(top_n).reset_index()
    counts.columns = ["city", "count"]
    return counts


def summary(df: pd.DataFrame) -> dict:
    with_salary = df.dropna(subset=["salary_avg"])
    return {
        "total": len(df),
        "with_salary": len(with_salary),
        "median_salary": float(with_salary["salary_avg"].median()) if len(with_salary) else None,
        "unique_skills": len({s for skills in df["skills"] for s in skills}),
    }
