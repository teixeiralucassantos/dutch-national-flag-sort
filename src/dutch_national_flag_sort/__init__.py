"""Three-way partitioning via the Dutch national flag algorithm, built from scratch."""

from .flag_sort import FlagSortError, sort_colors, three_way_partition

__version__ = "0.1.0"

__all__ = ["FlagSortError", "three_way_partition", "sort_colors"]
