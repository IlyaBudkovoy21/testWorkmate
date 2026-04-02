# Coffee Report

CLI-утилита для построения отчёта `median-coffee` по одному или нескольким CSV-файлам.

Пример запуска:

```bash
python3 main.py --files math.csv physics.csv programming.csv --report median-coffee
```

Архитектура отчётов расширяется через реестр `REPORTS` в `coffee_report/reports.py`.
Код покрыт тестами на `pytest`, а формат таблицы выводится в консоль без сторонних зависимостей.
