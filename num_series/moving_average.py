from typing import List, Sequence
import time
from collections import deque

def _check_window(window: int, n: int) -> None:
    if not isinstance(window, int) or window < 1:
        raise ValueError(f"window должно быть целым >= 1 (получено: {window})")
    if window > n:
        raise ValueError(f"window не может быть больше длины ряда (window={window}, n={n})")

def simple_moving_average(data: Sequence[float], window: int) -> List[float]:
    """SMA через бегущую сумму (O(n))."""
    _check_window(window, len(data))
    if not data:
        return []

    running = sum(data[:window])
    result = [running / window]

    for i in range(window, len(data)):
        running += data[i] - data[i - window]
        result.append(running / window)

    return result
def centered_moving_average(data: Sequence[float], window: int) -> List[float]:
    """Центрированное скользящее среднее (окно должно быть нечетным)."""
    if window % 2 == 0:
        raise ValueError("Для центрированного MA окно должно быть нечетным")
    
    _check_window(window, len(data))
    half_window = window // 2
    result = []
    
    for i in range(half_window, len(data) - half_window):
        current_window = data[i - half_window : i + half_window + 1]
        result.append(sum(current_window) / window)
        
    return result


def exponential_moving_average(data: Sequence[float], alpha: float) -> List[float]:
    """Экспоненциальное скользящее среднее (EMA)."""
    if not (0 < alpha <= 1):
        raise ValueError("alpha должно быть в диапазоне (0, 1]")
    if not data:
        return []

    result = [data[0]]
    for i in range(1, len(data)):
        ema_val = alpha * data[i] + (1 - alpha) * result[i - 1]
        result.append(ema_val)
        
    return result
def simple_moving_average_deque(data: Sequence[float], window: int) -> List[float]:
    """SMA с использованием deque (для бенчмарка)."""
    # (Код копируем из deque_average, чтобы избежать циклического импорта)
    _check_window(window, len(data))
    result = []
    d = deque()
    running_sum = 0.0
    for x in data:
        d.append(x)
        running_sum += x
        if len(d) > window:
            running_sum -= d.popleft()
        if len(d) == window:
            result.append(running_sum / window)
    return result

def benchmark_moving_average(data: Sequence[float], window: int, repeats: int = 1000) -> dict:
    """Замеряет среднее время выполнения SMA для list и deque."""
    _check_window(window, len(data))
    
    # Замер для list-реализации
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average(data, window)
    t_list = (time.perf_counter() - t0) / repeats
    
    # Замер для deque-реализации
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average_deque(data, window)
    t_deque = (time.perf_counter() - t0) / repeats
    
    return {"list": t_list, "deque": t_deque}