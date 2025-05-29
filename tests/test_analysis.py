from vacancy_dashboard import analysis, cleaner, sample_data


def _df():
    return cleaner.build_dataframe(sample_data.generate_sample(n=200))


def test_skill_demand_sorted():
    result = analysis.skill_demand(_df(), top_n=10)
    assert len(result) == 10
    assert result["count"].is_monotonic_decreasing


def test_median_salary_by_title_positive():
    result = analysis.median_salary_by_title(_df())
    assert (result["median_salary"] > 0).all()


def test_summary_keys():
    stats = analysis.summary(_df())
    assert set(stats) == {"total", "with_salary", "median_salary", "unique_skills"}
    assert stats["total"] == 200


def test_cities_counts():
    result = analysis.vacancies_by_city(_df())
    assert result["count"].sum() <= 200
    assert result["count"].is_monotonic_decreasing
