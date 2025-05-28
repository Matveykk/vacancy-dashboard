from pathlib import Path

from vacancy_dashboard import analysis, charts

TEMPLATE = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>Аналитика вакансий</title>
<style>
body {{ font-family: -apple-system, Segoe UI, Roboto, sans-serif; margin: 0; background: #f4f6fb; color: #1c2430; }}
header {{ background: #1c2430; color: #fff; padding: 28px 40px; }}
h1 {{ margin: 0; font-size: 24px; }}
.cards {{ display: flex; gap: 16px; padding: 24px 40px; flex-wrap: wrap; }}
.card {{ background: #fff; border-radius: 12px; padding: 18px 22px; box-shadow: 0 1px 4px rgba(0,0,0,.06); flex: 1; min-width: 180px; }}
.card .value {{ font-size: 28px; font-weight: 700; }}
.card .label {{ color: #6b7480; font-size: 13px; margin-top: 4px; }}
.charts {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px; padding: 8px 40px 40px; }}
.chart {{ background: #fff; border-radius: 12px; padding: 12px; box-shadow: 0 1px 4px rgba(0,0,0,.06); }}
.chart img {{ width: 100%; display: block; }}
</style>
</head>
<body>
<header><h1>Дашборд аналитики вакансий</h1></header>
<section class="cards">
  <div class="card"><div class="value">{total}</div><div class="label">Всего вакансий</div></div>
  <div class="card"><div class="value">{with_salary}</div><div class="label">С указанной зарплатой</div></div>
  <div class="card"><div class="value">{median}</div><div class="label">Медианная зарплата, руб</div></div>
  <div class="card"><div class="value">{skills}</div><div class="label">Уникальных навыков</div></div>
</section>
<section class="charts">
  <div class="chart"><img src="{skills_img}" alt="skills"></div>
  <div class="chart"><img src="{salary_title_img}" alt="salary by title"></div>
  <div class="chart"><img src="{experience_img}" alt="salary by experience"></div>
  <div class="chart"><img src="{cities_img}" alt="cities"></div>
</section>
</body>
</html>
"""


def build_dashboard(df, output_dir: str = "output") -> str:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    images = charts.render_all(df, output_dir)
    stats = analysis.summary(df)
    median = f"{stats['median_salary']:,.0f}".replace(",", " ") if stats["median_salary"] else "—"
    html = TEMPLATE.format(
        total=stats["total"],
        with_salary=stats["with_salary"],
        median=median,
        skills=stats["unique_skills"],
        skills_img=Path(images["skills"]).name,
        salary_title_img=Path(images["salary_title"]).name,
        experience_img=Path(images["experience"]).name,
        cities_img=Path(images["cities"]).name,
    )
    report_path = out / "dashboard.html"
    report_path.write_text(html, encoding="utf-8")
    return str(report_path)
