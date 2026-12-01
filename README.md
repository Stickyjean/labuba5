# Лабораторная работа 5. «Алгоритмическая обработка числовых рядов»

## Описание
Модульное консольное приложение на Python для генерации числовых рядов,
вычисления статистических показателей и скользящих средних.

**Вариант 3:** аналитический ряд `x[i] = sin(0.1·i) + U(-0.1, 0.1)`,
дополнительный показатель — разность max−min и индексы экстремумов.


## Установка зависимостей
```bash
# Создание виртуального окружения (опционально)
python -m venv .venv
.venv\Scripts\activate   # Windows
source .venv/bin/activate  # Linux/macOS

# Установка pytest
python -m pip install pytest

Запуск программы
Базовый запуск (вариант 3 по умолчанию):
python main.py --kind variant3 --n 100 --window 5 --seed 42

Все доступные типы рядов:
python main.py --kind random  --n 50 --window 3
python main.py --kind sine    --n 50 --window 3
python main.py --kind trend   --n 50 --window 3
python main.py --kind variant3 --n 50 --window 3

Примеры использования
Генерация + сохранение в JSON:
python main.py --kind variant3 --n 1000 --save data/v3.json

Загрузка из файла + анализ:
python main.py --load data/v3.json --window 7

Бенчмарк производительности:
python main.py --kind random --n 5000 --window 20 --benchmark

Полный пайплайн:
python main.py --kind variant3 --n 100 --save data/s.json --export data/s.csv --window 5 --benchmark

Запуск тестов:
# Все тесты
python -m pytest -v

# Отдельный модуль
python -m pytest tests/test_generator.py -v

# Фильтрация по имени
python -m pytest -k "median" -v

# Остановка на первой ошибке
python -m pytest -x

Автономный запуск (без pytest):
python run_self_tests.py

