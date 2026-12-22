"""The Dutch national flag algorithm, built from scratch: sorts a
sequence containing only three distinct categories (classically
pictured as the three colors of the Dutch flag) into contiguous
groups, in a single O(n) pass using only constant extra space - no
counting pass and no auxiliary buckets needed."""

from __future__ import annotations

from typing import Callable, TypeVar

__all__ = ["FlagSortError", "three_way_partition", "sort_colors"]

T = TypeVar("T")


class FlagSortError(ValueError):
    pass


def three_way_partition(
    items: list[T],
    classify: Callable[[T], int],
) -> list[T]:
    """Returns a new list with `items` rearranged so that every
    element classified 0 (by the `classify` function, which must
    return 0, 1, or 2 for every element) comes before every element
    classified 1, which comes before every element classified 2 -
    using three pointers that each track a boundary of one already-
    settled region, so every element is inspected at most once.

    `low` marks the end of the settled "0" region, `high` marks the
    start of the settled "2" region, and `mid` is the current
    element being classified - everything between `mid` and `high`
    is still unclassified. A "1" element is already in its place,
    so `mid` simply advances; a "0" is swapped back into the "0"
    region and `low`/`mid` both advance (the swapped-in element at
    `mid` is now known to be a "1", already classified); a "2" is
    swapped to the front of the "2" region and `high` retreats, but
    `mid` does not advance, because the element swapped into `mid`'s
    place hasn't been classified yet.
    """
    result = list(items)
    low, mid, high = 0, 0, len(result) - 1

    while mid <= high:
        category = classify(result[mid])
        if category == 0:
            result[low], result[mid] = result[mid], result[low]
            low += 1
            mid += 1
        elif category == 1:
            mid += 1
        elif category == 2:
            result[mid], result[high] = result[high], result[mid]
            high -= 1
        else:
            raise FlagSortError(f"classify() must return 0, 1, or 2, got {category!r}")

    return result


def sort_colors(colors: list[int]) -> list[int]:
    """The direct special case this algorithm is best known for:
    sorting a list already made up of the integers 0, 1, and 2 (the
    classic "sort colors" problem), by classifying each element as
    itself."""
    if any(color not in (0, 1, 2) for color in colors):
        raise FlagSortError("sort_colors requires every element to be 0, 1, or 2")
    return three_way_partition(colors, classify=lambda color: color)
