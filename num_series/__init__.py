"""Пакет алгоритмической обработки числовых рядов."""
from .generator import random_series, sine_series, trend_series, variant3_series
from .stats import mean, median, spread, summarize, max_min_info
from .moving_average import (
    simple_moving_average,
    centered_moving_average,
    exponential_moving_average,
    benchmark_moving_average,
    simple_moving_average_deque,
)
from .deque_average import (
    simple_moving_average_deque as sma_deque,
    centered_moving_average_deque,
    exponential_moving_average_deque,
)
from .io_json import save_series_json, load_series_json
from .io_file import load_series_txt, load_series_csv, load_series_auto

__all__ = [
    # Генераторы
    "random_series", "sine_series", "trend_series", "variant3_series",
    # Статистика
    "mean", "median", "spread", "summarize", "max_min_info",
    # Скользящие средние (list)
    "simple_moving_average", "centered_moving_average", "exponential_moving_average",
    "benchmark_moving_average", "simple_moving_average_deque",
    # Скользящие средние (deque)
    "sma_deque", "centered_moving_average_deque", "exponential_moving_average_deque",
    # Ввод-вывод
    "save_series_json", "load_series_json",
    "load_series_txt", "load_series_csv", "load_series_auto",
]

__version__ = "1.1.0"