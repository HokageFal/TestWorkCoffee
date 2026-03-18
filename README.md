Скрипт формирует отчёты по CSV-файлам.

Поддерживает расширение через добавление новых отчётов в папку reports.

Пример запуска:
python main.py --files data.csv --report median-coffee

Запуск тестов:
pytest

Запуск конкретного теста:
pytest tests/test_median_coffee.py

Запуск с подробным выводом:
pytest -v

(опционально) покрытие тестами:
pytest --cov=.
