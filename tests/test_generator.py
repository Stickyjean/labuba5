"""Тесты модуля num_series.generator."""
import pytest
from num_series.generator import (
    random_series, sine_series, trend_series, variant3_series, _validate_n,
)


class TestValidateN:
    @pytest.mark.parametrize("n", [1, 5, 100, 1000])
    def test_positive_int_passes(self, n):
        _validate_n(n)

    @pytest.mark.parametrize("n", [0, -1, -100])
    def test_zero_and_negative_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    @pytest.mark.parametrize("n", [3.5, -0.1, 1.0000001])
    def test_non_integer_float_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    @pytest.mark.parametrize("n", ["5", "abc", None, [5], {"n": 5}])
    def test_bad_types_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    def test_float_integral_passes(self):
        _validate_n(3.0)


class TestRandomSeries:
    def test_length(self):
        assert len(random_series(10, seed=1)) == 10

    def test_reproducible_with_seed(self):
        assert random_series(20, seed=42) == random_series(20, seed=42)

    def test_different_seeds_differ(self):
        assert random_series(20, seed=1) != random_series(20, seed=2)

    def test_within_bounds(self):
        data = random_series(100, low=-5, high=5, seed=0)
        assert all(-5 <= x <= 5 for x in data)

    def test_low_ge_high_raises(self):
        with pytest.raises(ValueError, match="low должно быть меньше high"):
            random_series(5, low=10, high=5)


class TestSineSeries:
    def test_length(self):
        assert len(sine_series(30, seed=0)) == 30

    def test_reproducible(self):
        assert sine_series(30, noise=0.5, seed=7) == sine_series(30, noise=0.5, seed=7)

    def test_zero_noise_deterministic(self):
        a = sine_series(20, noise=0.0, seed=1)
        b = sine_series(20, noise=0.0, seed=999)
        assert a == b


class TestTrendSeries:
    def test_linear_without_noise(self):
        data = trend_series(5, start=0, step=2.0, noise=0.0)
        assert data == [0.0, 2.0, 4.0, 6.0, 8.0]

    def test_length(self):
        assert len(trend_series(15, seed=0)) == 15


class TestVariant3Series:
    def test_length(self):
        assert len(variant3_series(50, seed=1)) == 50

    def test_reproducible(self):
        assert variant3_series(30, seed=7) == variant3_series(30, seed=7)

    def test_values_bounded(self):
        # sin(0.1*i) in [-1,1] + uniform(-0.1, 0.1) in [-0.1, 0.1] => [-1.1, 1.1]
        data = variant3_series(100, seed=0)
        assert all(-1.2 <= x <= 1.2 for x in data)

    def test_invalid_n_raises(self):
        with pytest.raises(ValueError):
            variant3_series(0)