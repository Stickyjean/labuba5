import argparse
import sys
from typing import List

# Импортируем всё необходимое из нашего пакета
from num_series import (
    random_series, sine_series, trend_series, variant3_series,
    summarize, max_min_info,
    simple_moving_average, centered_moving_average, exponential_moving_average,
    benchmark_moving_average,
    save_series_json, load_series_auto,
)
import csv
# Импортируем функции для Варианта 3
from num_series.generator import variant3_series
from num_series.stats import max_min_info


def build_series(kind: str, n: int, seed: int) -> List[float]:
    if kind == "random":
        return random_series(n, low=-50, high=50, seed=seed)
    if kind == "sine":
        return sine_series(n, amplitude=10, frequency=2, noise=1.5, seed=seed)
    if kind == "trend":
        return trend_series(n, start=0, step=1.0, noise=0.5, seed=seed)
    if kind == "variant3":
        return variant3_series(n, seed=seed)
    raise ValueError(f"Неизвестный тип ряда: {kind!r}")


def obtain_series(args):
    if args.load:
        data = load_series_auto(args.load)
        return data, f"файл: {args.load}"
    data = build_series(args.kind, args.n, args.seed)
    return data, f"сгенерирован ({args.kind}, n={args.n}, seed={args.seed})"


def export_series_csv(path: str, data: List[float]) -> None:
    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["i", "value"])
            for i, v in enumerate(data):
                w.writerow([i, v])
    except OSError as err:
        raise ValueError(f"Не удалось записать CSV {path}: {err}") from err


def print_series(title: str, values: List[float], fmt: str = "{:>10.3f}") -> None:
    """Печатает ряд в одну строку с выравниванием."""
    print(f"\n{title} (n={len(values)}):")
    if values:
        print(" " + " ".join(fmt.format(v) for v in values))
    else:
        print(" [пусто]")


def print_header(kind: str, n: int) -> None:
    print("=" * 60)
    print(f"Тип ряда: {kind}, n = {n}")
    print("-" * 60)


def print_stats(stats: dict) -> None:
    """Печатает блок базовых статистических показателей."""
    print(f"Среднее арифметическое : {stats['mean']:>10.4f}")
    print(f"Медиана                : {stats['median']:>10.4f}")
    print(f"Размах (max - min)     : {stats['spread']:>10.4f}")
    print(f"min / max              : {stats['min']:>10.4f} / {stats['max']:>10.4f}")


def print_footer() -> None:
    print("=" * 60)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Алгоритмическая обработка числовых рядов",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--load", metavar="PATH",
    help="загрузить ряд из файла (.json/.txt/.csv)")
    parser.add_argument("--save", metavar="PATH",
    help="сохранить ряд в JSON-файл")
    parser.add_argument("--export", metavar="FILE",
    help="экспортировать ряд в CSV (i, value)")
    # Добавили variant3 в список доступных типов
    parser.add_argument("--kind", choices=["random", "sine", "trend", "variant3"], default="sine",
                        help="тип генерируемого ряда")
    parser.add_argument("--n", type=int, default=20,
                        help="количество точек в ряде")
    parser.add_argument("--window", type=int, default=3,
                        help="размер окна для скользящей средней")
    parser.add_argument("--alpha", type=float, default=0.3,
                        help="коэффициент сглаживания для EMA, 0 < alpha <= 1")
    parser.add_argument("--seed", type=int, default=42,
                        help="зерно ГПСЧ для воспроизводимости")
    # Добавили флаг бенчмарка
    parser.add_argument("--benchmark", action="store_true", 
                        help="замерить время выполнения SMA для list и deque")
    return parser


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        data, source = obtain_series(args)
    except ValueError as err:
        print(f"Ошибка получения ряда: {err}", file=sys.stderr)
        return 1

    if args.save:
        meta = {"source": source}
        if not args.load:
            meta.update({"kind": args.kind, "seed": args.seed})
        try:
            save_series_json(data, args.save, meta=meta)
            print(f"[сохранено] {args.save} ({len(data)} точек)")
        except ValueError as err:
            print(f"Ошибка сохранения: {err}", file=sys.stderr)
            return 1

    if args.export:
        try:
            export_series_csv(args.export, data)
            print(f"[экспортировано] {args.export} ({len(data)} точек)")
        except ValueError as err:
            print(f"Ошибка экспорта: {err}", file=sys.stderr)
            return 1

    try:
        stats = summarize(data)
        sma = simple_moving_average(data, args.window)
        ema = exponential_moving_average(data, args.alpha)
        cma = (
            centered_moving_average(data, args.window)
            if args.window % 2 == 1 else None
        )
    except ValueError as err:
        print(f"Ошибка анализа: {err}", file=sys.stderr)
        return 1

    print_header(args.kind, args.n)
    print_stats(stats)

    if args.kind == "variant3":
        mm_info = max_min_info(data)
        print(f"Разность max-min (по модулю): {mm_info['diff_abs']:.4f}")
        print(f"Индекс максимума: {mm_info['max_index']} (значение: {mm_info['max_val']:.4f})")
        print(f"Индекс минимума: {mm_info['min_index']} (значение: {mm_info['min_val']:.4f})")

    print_series("Исходный ряд", data)
    print_series(f"SMA (window={args.window})", sma)
    print_series(f"EMA (alpha={args.alpha})", ema)

    if cma is not None:
        print_series(f"Центрированное MA (window={args.window})", cma)
    else:
        print("\nЦентрированное MA не рассчитано (окно должно быть нечётным)")

    if args.benchmark:
        print("-" * 60)
        print("Замер времени выполнения SMA (среднее за 1000 повторов):")
        bench_data = data if len(data) >= 100 else data * 10
        timings = benchmark_moving_average(bench_data, args.window, repeats=1000)
        print(f"  list  : {timings['list']:.8f} с")
        print(f"  deque : {timings['deque']:.8f} с")
        print(f"  отношение (list/deque): {timings['list']/timings['deque']:.2f}")

    print_footer()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())