from vacancy_dashboard import cleaner


def _raw():
    return [
        {
            "id": "1",
            "name": "Python Developer",
            "area": {"name": "Москва"},
            "experience": {"name": "1-3 года"},
            "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
            "key_skills": [{"name": "Python"}, {"name": "Django"}],
        },
        {
            "id": "1",
            "name": "Python Developer",
            "area": {"name": "Москва"},
            "experience": {"name": "1-3 года"},
            "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
            "key_skills": [{"name": "Python"}],
        },
        {
            "id": "2",
            "name": "Data Analyst",
            "area": {"name": "Казань"},
            "experience": {"name": "Нет опыта"},
            "salary": None,
            "key_skills": [{"name": "SQL"}],
        },
    ]


def test_deduplicates_by_id():
    df = cleaner.build_dataframe(_raw())
    assert len(df) == 2


def test_average_salary_computed():
    df = cleaner.build_dataframe(_raw())
    row = df[df["id"] == "1"].iloc[0]
    assert row["salary_avg"] == 125000


def test_missing_salary_is_none():
    df = cleaner.build_dataframe(_raw())
    row = df[df["id"] == "2"].iloc[0]
    assert row["salary_avg"] is None or (row["salary_avg"] != row["salary_avg"])


def test_foreign_currency_excluded():
    raw = [{
        "id": "3", "name": "Dev", "area": {"name": "X"},
        "experience": {"name": "1-3 года"},
        "salary": {"from": 5000, "to": 6000, "currency": "USD"},
        "key_skills": [],
    }]
    df = cleaner.build_dataframe(raw)
    assert df.iloc[0]["salary_avg"] is None or (df.iloc[0]["salary_avg"] != df.iloc[0]["salary_avg"])
