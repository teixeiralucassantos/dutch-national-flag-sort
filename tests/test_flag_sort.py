import random

import pytest

from dutch_national_flag_sort import FlagSortError, sort_colors, three_way_partition


class TestSortColors:
    def test_the_classic_sort_colors_example(self):
        assert sort_colors([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]

    def test_an_empty_list(self):
        assert sort_colors([]) == []

    def test_a_single_element(self):
        assert sort_colors([0]) == [0]

    def test_all_the_same_color(self):
        assert sort_colors([2, 2, 2]) == [2, 2, 2]

    def test_already_sorted_input(self):
        assert sort_colors([0, 0, 1, 1, 2, 2]) == [0, 0, 1, 1, 2, 2]

    def test_reverse_sorted_input(self):
        assert sort_colors([2, 2, 1, 1, 0, 0]) == [0, 0, 1, 1, 2, 2]

    def test_rejects_a_value_outside_zero_one_two(self):
        with pytest.raises(FlagSortError):
            sort_colors([0, 1, 3])


class TestThreeWayPartitionWithACustomClassifier:
    def test_partitioning_words_by_length_category(self):
        words = ["banana", "apple", "cherry", "date", "fig"]
        result = three_way_partition(
            words, classify=lambda w: 0 if len(w) <= 4 else (1 if len(w) == 5 else 2)
        )
        short = {w for w in words if len(w) <= 4}
        medium = {w for w in words if len(w) == 5}
        long_ = {w for w in words if len(w) > 5}
        assert set(result[: len(short)]) == short
        assert set(result[len(short) : len(short) + len(medium)]) == medium
        assert set(result[len(short) + len(medium) :]) == long_

    def test_rejects_a_classify_result_outside_zero_one_two(self):
        with pytest.raises(FlagSortError):
            three_way_partition([1, 2, 3], classify=lambda x: x)

    def test_does_not_mutate_the_original_list(self):
        original = [2, 0, 1]
        three_way_partition(original, classify=lambda x: x)
        assert original == [2, 0, 1]


class TestRandomStressAgainstBuiltinSort:
    def test_many_random_color_lists_match_pythons_sorted(self):
        """The core correctness property: sorting a list of 0s,
        1s, and 2s via the three-pointer partitioning scheme must
        produce exactly the same result as Python's own sorted()
        - confirming the low/mid/high pointer bookkeeping never
        drops, duplicates, or misclassifies an element across many
        random inputs of varying composition."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 30)
            colors = [rng.randint(0, 2) for _ in range(n)]
            assert sort_colors(colors) == sorted(colors)
