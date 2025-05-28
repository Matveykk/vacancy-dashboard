import argparse
import json
from pathlib import Path

from vacancy_dashboard import cleaner, sample_data
from vacancy_dashboard.collector import CollectorError, collect_vacancies
from vacancy_dashboard.dashboard import build_dashboard


def main():
    parser = argparse.ArgumentParser(description="Сбор данных и построение дашборда по вакансиям")
    parser.add_argument("--query", default="python developer")
    parser.add_argument("--pages", type=int, default=5)
    parser.add_argument("--sample", action="store_true", help="Использовать оффлайн-датасет")
    parser.add_argument("--output", default="output")
    args = parser.parse_args()

    if args.sample:
        raw = sample_data.generate_sample()
    else:
        try:
            raw = collect_vacancies(args.query, max_pages=args.pages)
        except CollectorError as exc:
            print(f"ошибка сбора: {exc}")
            return

    Path(args.output).mkdir(parents=True, exist_ok=True)
    Path(args.output, "raw.json").write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")

    df = cleaner.build_dataframe(raw)
    report = build_dashboard(df, args.output)
    print(f"собрано вакансий: {len(df)}")
    print(f"дашборд: {report}")


if __name__ == "__main__":
    main()
