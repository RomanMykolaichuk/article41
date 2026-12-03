# ARTICLE41

Дослідницький стенд адаптивного багатокритеріального оцінювання абстрактної інформаційної системи на синтетичних даних. Агент адаптує оцінювач, а не систему. Експериментальних результатів ще немає.

## Запуск (Python 3.11)
```sh
git clone https://github.com/RomanMykolaichuk/article41.git
cd article41
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pytest -q
python -m article41
```

[Дорожня карта](ROADMAP.md) · [Концепція](docs/concept.md) · [Стандарт](docs/engineering.md) · [Звіт спринту 0](reports/sprint_00.md) · [Використання ШІ](AI_USAGE.md)
