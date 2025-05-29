# Vacancy Analytics Dashboard

Дашборд аналитики данных о вакансиях: сбор, очистка и визуализация.

## Возможности

- Сбор вакансий через публичный API (hh.ru) с постраничной пагинацией
- Очистка и нормализация датасета в pandas (дедупликация, разбор зарплат, нормализация ролей)
- Аналитика: востребованность навыков, медианная зарплата по ролям и опыту, распределение по городам
- Графики на matplotlib и сборка HTML-дашборда
- Оффлайн-режим на сгенерированном датасете для демонстрации без сети

## Стек

Python, requests, pandas, matplotlib.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

Демо на оффлайн-датасете:

```bash
python -m vacancy_dashboard.cli --sample
```

Сбор реальных данных:

```bash
python -m vacancy_dashboard.cli --query "python developer" --pages 5
```

Результат — `output/dashboard.html` и PNG-графики рядом с ним.

## Тесты

```bash
pytest
```
