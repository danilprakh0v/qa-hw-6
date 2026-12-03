<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&amp;color=gradient&amp;customColorList=12,13,14&amp;height=160&amp;text=QA%20%2F%20HW%2006&amp;fontSize=48&amp;fontColor=ffffff&amp;fontAlignY=38" width="100%" alt="QA Homework 06" />

# Статический анализ и CI

[![GitHub Actions](https://github.com/danilprakh0v/qa-hw-6/actions/workflows/static-analysis.yml/badge.svg?branch=main)](https://github.com/danilprakh0v/qa-hw-6/actions/workflows/static-analysis.yml)
![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![Java 17](https://img.shields.io/badge/Java-17-ED8B00?style=flat-square&logo=openjdk&logoColor=white)

[Быстрый старт](#быстрый-старт) · [Порядок проверок](#порядок-проверок) · [Отчёты](#отчёты)

</div>

Учебный проект по QA на примере Python-клиента для работы со счетами. Один запуск проверяет форматирование, сложность, типы, мёртвый код и потенциальные уязвимости, затем выполняет весь набор тестов. Системные тесты проверяют регистрацию и повторный вход через комплектный Java-сервер.

## Быстрый старт

Понадобятся **Python 3.11** и **Java 17**. Команда `java -version` должна показывать Java 17.

```bash
git clone https://github.com/danilprakh0v/qa-hw-6.git
cd qa-hw-6
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/static_analysis.py static-analysis.md
```

В PowerShell виртуальное окружение активируется командой `.venv\Scripts\Activate.ps1`. Для запуска только тестов выполни `python -m pytest`. Системная фикстура сама выбирает свободный порт, запускает сервер и останавливает его после тестов.

## Порядок проверок

```mermaid
flowchart LR
    A["Black"] --> B["Flake8"] --> C["CCR001 ≤ 7"] --> D["Pyrefly"]
    D --> E["Vulture"] --> F["Bandit"] --> G["pytest"]
    G --> H["Markdown-отчёт"]
```

| Этап | Что проверяется |
| --- | --- |
| **1. Black** | Форматирование исходников, тестов, скрипта CI и белого списка в режиме `--check --diff` |
| **2. Flake8** | Стиль и базовые ошибки в `src/` |
| **3. CCR001** | Когнитивная сложность методов в `src/` с порогом 7 |
| **4. Pyrefly** | Типы по конфигурации `pyrefly.toml` |
| **5. Vulture** | Мёртвый код в `src/` и отдельная диагностика `tests/` |
| **6. Bandit** | Потенциальные уязвимости в `src/` без фильтра по уровню и отдельная диагностика `tests/` |
| **7. pytest** | Модульные, интеграционные и системные тесты |

GitHub Actions запускает цепочку на `push` и `pull_request`. Сбой обязательной проверки останавливает цепочку. Дополнительные сканирования тестов сохраняют собственный вывод и коды возврата. Успешный запуск публикует Markdown в **Job Summary** и как artifact **static-analysis**.

## Структура проекта

| Путь | Назначение |
| --- | --- |
| [`src/ru/hse/`](src/ru/hse/) | Клиент, менеджер аккаунтов, интерфейсы источников данных и обработка ответов |
| [`tests/`](tests/) · [`server/`](server/) | Набор pytest и Java-сервер для системных сценариев |
| [`scripts/static_analysis.py`](scripts/static_analysis.py) | Общая точка входа для локальных проверок и CI |
| [`.github/workflows/static-analysis.yml`](.github/workflows/static-analysis.yml) | Настройка окружения, запуск проверок и публикация отчёта |

## Отчёты

- [Разбор правок](REPORT.md) — причины замечаний, решения и сравнение результатов до и после.
- [Исходный вывод](docs/before.log) и [итоговый локальный отчёт](docs/local-analysis.md) — команды, вывод анализаторов и коды возврата.
- [Подтверждённый прогон](https://github.com/danilprakh0v/qa-hw-6/actions/runs/47180445539) — шесть обязательных проверок с кодом `0` и **71 пройденный тест**, включая два системных.
