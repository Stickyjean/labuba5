from typing import Dict, Sequence

def  _ensure_not_empty(data: Sequence[float]) -> None:
    if not data:
        raise ValueError("Ряд пуст расчет статистики невозможен")

def mean(data: Sequence[float]) -> float:
    """Среднее арифметическое."""
    _ensure_not_empty(data)
    return sum(data)/len(data)

def median(data: Sequence[float]) -> float:
    """Медиана (устойчива к выбросам)"""
    _ensure_not_empty(data)
    s = sorted(data)
    k = len(s)//2
    if len(s)%2:
        return float(s[k])
    return (s[k - 1] + s[k]) / 2.0

def spread(data: Sequence[float]) -> float:
    """Размах ряда: max - min."""
    _ensure_not_empty(data)
    return float(max(data) - min(data))

def summarize(data: Sequence[float]) -> Dict[str, float]:
    """Сводный отчет: count, mean, median, spread, min, max."""
    _ensure_not_empty(data)
    return{
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "spread": spread(data),
        "min": float(min(data)),
        "max": float(max(data)),
    }

def max_min_info(data: Sequence[float]) -> Dict[str, float]:
    """Вариант 3: Разность max-min по модулю и индексы."""
    _ensure_not_empty(data)
    max_val = max(data)
    min_val = min(data)
    max_idx = data.index(max_val)
    min_idx = data.index(min_val)
    
    return {
        "diff_abs": float(abs(max_val - min_val)),
        "max_index": max_idx,
        "min_index": min_idx,
        "max_val": float(max_val),
        "min_val": float(min_val)
    }