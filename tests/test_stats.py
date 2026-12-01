"""Тесты модуля num_series.stats."""
import pytest
from num_series.stats import mean, median, spread, summarize, max_min_info


class TestMean:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1.0), ([1, 2, 3], 2.0), ([1, 2, 3, 4], 2.5),
        ([-5, 5], 0.0), ([0, 0, 0], 0.0),
    ])
    def test_basic(self, data, expected):
        assert mean(data) == pytest.approx(expected)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="пуст"):
            mean([])


class TestMedian:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1), ([1, 2, 3], 2), ([3, 1, 2], 2),
        ([1, 2, 3, 4], 2.5), ([4, 1, 3, 2], 2.5),
    ])
    def test_basic(self, data, expected):
        assert median(data) == pytest.approx(expected)

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            median([])

    def test_resistant_to_outlier(self):
        assert median([1, 2, 3, 4, 5]) == 3
        assert median([1, 2, 3, 4, 1000]) == 3


class TestSpread:
    @pytest.mark.parametrize("data,expected", [
        ([5], 0), ([1, 2, 3], 2), ([-10, 10], 20), ([0, 0, 0], 0),
    ])
    def test_basic(self, data, expected):
        assert spread(data) == expected

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            spread([])


class TestSummarize:
    def test_keys(self):
        s = summarize([1, 2, 3, 4, 5])
        assert set(s) == {"count", "mean", "median", "spread", "min", "max"}

    def test_values(self):
        s = summarize([1, 2, 3, 4, 5])
        assert s["count"] == 5
        assert s["mean"] == pytest.approx(3.0)
        assert s["median"] == 3
        assert s["spread"] == 4
        assert s["min"] == 1
        assert s["max"] == 5

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            summarize([])


class TestMaxMinInfo:
    def test_basic(self):
        info = max_min_info([1, 5, 3, 9, 2])
        assert info["max_val"] == 9
        assert info["min_val"] == 1
        assert info["max_index"] == 3
        assert info["min_index"] == 0
        assert info["diff_abs"] == pytest.approx(8.0)

    def test_single_element(self):
        info = max_min_info([42.0])
        assert info["max_index"] == 0
        assert info["min_index"] == 0
        assert info["diff_abs"] == pytest.approx(0.0)

    def test_empty_raises(self):
        with pytest.raises(ValueError):
            max_min_info([])