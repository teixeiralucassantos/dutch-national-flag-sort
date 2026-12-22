# dutch-national-flag-sort

The Dutch national flag algorithm, built entirely from scratch:
three-way partitioning of a sequence into three contiguous groups
(classically pictured as the three stripes of the Dutch flag), in a
single O(n) pass using only constant extra space.

## Decisions worth knowing

- **Three pointers (`low`, `mid`, `high`) each track the boundary
  of an already-settled region**, so every element is inspected
  exactly once. `low` marks where the "0" region ends, `high`
  marks where the "2" region begins, and everything between `mid`
  and `high` is still unclassified.
- **A classified "2" does not advance `mid`, but a classified "0"
  does.** Swapping a "2" to the high end brings an *unexamined*
  element into `mid`'s position, which must be classified next -
  but swapping a "0" to the low end brings an element that's
  already been passed over (and is therefore known to be a "1")
  into `mid`'s position, so advancing past it is safe. Getting this
  asymmetry backwards is the single most common bug in
  implementations of this algorithm.
- **`three_way_partition` takes an arbitrary `classify` function**
  rather than assuming the elements already are 0, 1, or 2 - this
  is the same algorithm used for the "sort colors" problem, median-
  of-three-style partitioning, or any other scenario with exactly
  three categories, such as triaging records into priority tiers.
  `sort_colors` is provided as the direct special case for plain
  0/1/2 integer lists.
- **An honest performance finding, not hidden**: on 500,000
  three-valued elements, this single-pass, comparison-free
  implementation did not actually outperform Python's built-in
  `sorted()` (confirmed directly in the demo). `sorted()` is a
  highly optimized C-implemented Timsort, while this
  implementation's classification and swapping loop pays Python-
  level interpreter overhead per element - the algorithmic
  advantage (one pass, no comparisons) is real, but doesn't
  translate into a wall-clock win over a mature built-in sort in
  CPython specifically.

## Usage

```python
from dutch_national_flag_sort import sort_colors, three_way_partition

sort_colors([2, 0, 2, 1, 1, 0])  # [0, 0, 1, 1, 2, 2]

three_way_partition(
    ["banana", "fig", "date", "apple", "cherry"],
    classify=lambda w: 0 if len(w) <= 4 else (1 if len(w) == 5 else 2),
)
```

## Tests

`pytest` (11 tests) plus an end-to-end demo: the classic sort-
colors example, a ticket-triage scenario using a custom classifier,
rejecting out-of-range input, a direct performance comparison
against `sorted()` on 500,000 elements (with the honest result
reported either way), and 300 random lists plus edge cases matching
`sorted()`.

- `test_many_random_color_lists_match_pythons_sorted` is the
  strongest available correctness check - confirming the
  three-pointer scheme's asymmetric advance logic (described above)
  never misclassifies an element across many random inputs.

## Known limitations

- `classify` must return exactly 0, 1, or 2 for every element; any
  other return value is rejected rather than silently ignored.
- As measured in the demo, this does not run faster in practice
  than Python's built-in `sorted()`, even though it does strictly
  fewer comparisons algorithmically - its advantage is more
  pronounced in languages without such a highly optimized built-in
  sort, or when `classify` itself is expensive enough that avoiding
  repeated comparisons matters more than per-element loop overhead.
