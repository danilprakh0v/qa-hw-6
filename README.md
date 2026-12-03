<div align="center">

<img src="docs/assets/readme-hero.svg" width="100%" alt="QA · Домашнее задание 06" />

# Статический анализ и CI

От форматирования Python-кода до системных тестов с Java-сервером.

[![Статус GitHub Actions](https://github.com/danilprakh0v/qa-hw-6/actions/workflows/static-analysis.yml/badge.svg?branch=main)](https://github.com/danilprakh0v/qa-hw-6/actions/workflows/static-analysis.yml)

**Python 3.11** · **Java 17** · **pytest**

[Запустить локально](#локальный-запуск) · [Посмотреть проверки](#цепочка-ci) · [Открыть отчёты](#отчёты)

</div>

---

## Результат

| Статический анализ | Тесты | GitHub Actions |
| :---: | :---: | :---: |
| **6 из 6** проверок с кодом `0` | **71** пройден · **2** системных | [Подтверждённый прогон](https://github.com/danilprakh0v/qa-hw-6/actions/runs/47180445539) |

Системные тесты проверяют регистрацию и повторный вход через Python-клиент. Фикстура запускает комплектный Java-сервер на свободном порту, ждёт готовности и останавливает его после тестов.

## Локальный запуск

Установи **Python 3.11** и **Java 17** и убедись, что `java -version` показывает версию 17.

```bash
git clone https://github.com/danilprakh0v/qa-hw-6.git
cd qa-hw-6
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/static_analysis.py static-analysis.md
```

Отчёт появится в `static-analysis.md`. Для запуска только тестов используй `python -m pytest`.

<details>
<summary>Виртуальное окружение в PowerShell</summary>

После клонирования репозитория и перехода в его каталог выполни:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Затем выполни две последние команды из основного блока.

</details>

## Цепочка CI

| | Инструмент | Проверка |
| ---: | --- | --- |
| 1 | **Black** | Форматирование с `--check --diff` |
| 2 | **Flake8** | Стиль и базовые ошибки в `src/` |
| 3 | **Flake8 · CCR001** | Когнитивная сложность в `src/` ≤ 7 |
| 4 | **Pyrefly** | Типизация по [`pyrefly.toml`](pyrefly.toml) |
| 5 | **Vulture** | Мёртвый код в `src/` и диагностика `tests/` |
| 6 | **Bandit** | Потенциальные уязвимости в `src/` и диагностика `tests/` |
| 7 | **pytest** | Модульные, интеграционные и системные тесты |

[Workflow](.github/workflows/static-analysis.yml) запускается на `push` и `pull_request`. [Общий скрипт](scripts/static_analysis.py) выполняет проверки последовательно и останавливается при сбое обязательного шага. Вывод и коды возврата дополнительных сканирований `tests/` сохраняются в отчёте. GitHub Actions публикует его в Job Summary и прикладывает как artifact успешного запуска.

## Отчёты

| Материал | Что внутри |
| --- | --- |
| [Аналитический разбор](REPORT.md) | Причины ошибок, обоснование изменений и разбор срабатываний в тестах |
| [Исходный вывод](docs/before.log) · [Итоговый локальный вывод](docs/local-analysis.md) | Команды, сообщения инструментов и коды возврата до и после правок |
| [Artifact GitHub Actions](https://github.com/danilprakh0v/qa-hw-6/actions/runs/47180445539/artifacts/15761323610) | Фактический Markdown-отчёт подтверждённого Linux-прогона |

Исходники клиента находятся в [`src/ru/hse/`](src/ru/hse/), сценарии pytest — в [`tests/`](tests/), сервер и его зависимости — в [`server/`](server/).
