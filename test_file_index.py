import random
import sys
from time import perf_counter
import os
import tempfile
import unittest

from file_index import (
    collect_files, bubble_sort, selection_sort, insertion_sort,
    merge_sort, quick_sort, linear_search, binary_search,
)

SORTS = [bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort]


def make_file(root, relative):
    """Create an empty file at a slash-separated path under root."""
    full = os.path.join(root, *relative.split("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w"):
        pass


class TestTraversal(unittest.TestCase):
    def test_empty_root(self):
        with tempfile.TemporaryDirectory() as root:
            paths, warnings = collect_files(root)
            self.assertEqual(paths, [])
            self.assertEqual(warnings, [])

    def test_one_file(self):
        with tempfile.TemporaryDirectory() as root:
            make_file(root, "a.txt")
            paths, _ = collect_files(root)
            self.assertEqual(set(paths), {"a.txt"})

    def test_nested_levels(self):
        with tempfile.TemporaryDirectory() as root:
            for rel in ["a.txt", "notes.md", "reports/b.txt",
                        "reports/archive/c.py"]:
                make_file(root, rel)
            paths, warnings = collect_files(root)
            self.assertEqual(
                set(paths),
                {"a.txt", "notes.md", "reports/b.txt",
                 "reports/archive/c.py"},
            )
            self.assertEqual(len(paths), 4)
            self.assertEqual(warnings, [])

    def test_invalid_root_raises(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                collect_files(os.path.join(root, "does_not_exist"))

    def test_file_as_root_raises(self):
        with tempfile.TemporaryDirectory() as root:
            make_file(root, "a.txt")
            with self.assertRaises(ValueError):
                collect_files(os.path.join(root, "a.txt"))

    def test_symlink_skipped(self):
        with tempfile.TemporaryDirectory() as root:
            make_file(root, "real.txt")
            try:
                os.symlink(os.path.join(root, "real.txt"),
                           os.path.join(root, "link.txt"))
            except (OSError, NotImplementedError):
                self.skipTest("symlinks not supported on this system")
            paths, _ = collect_files(root)
            self.assertEqual(set(paths), {"real.txt"})


class TestSorts(unittest.TestCase):
    CASES = {
        "empty": [],
        "one item": ["a.txt"],
        "ordered": ["a.txt", "b.txt", "c.txt"],
        "reversed": ["c.txt", "b.txt", "a.txt"],
        "duplicates": ["b.txt", "a.txt", "b.txt", "a.txt", "c.txt"],
    }

    def test_all_sorts_all_cases(self):
        for sort in SORTS:
            for name, data in self.CASES.items():
                with self.subTest(sort=sort.__name__, case=name):
                    original = data.copy()
                    result = sort(data)
                    self.assertEqual(result, sorted(original))
                    self.assertEqual(data, original)  # input unchanged
                    self.assertIsNot(result, data)    # new list returned

    def test_sorts_agree_on_paths(self):
        paths = ["reports/b.txt", "a.txt", "reports/archive/c.py", "notes.md"]
        expected = ["a.txt", "notes.md", "reports/archive/c.py",
                    "reports/b.txt"]
        for sort in SORTS:
            with self.subTest(sort=sort.__name__):
                self.assertEqual(sort(paths), expected)


class TestSearches(unittest.TestCase):
    PATHS = ["a.txt", "notes.md", "reports/archive/c.py", "reports/b.txt"]

    def test_first_middle_last(self):
        for index, target in enumerate(self.PATHS):
            with self.subTest(target=target):
                self.assertEqual(linear_search(self.PATHS, target), index)
                self.assertEqual(binary_search(self.PATHS, target), index)

    def test_absent_target(self):
        self.assertEqual(linear_search(self.PATHS, "missing.txt"), -1)
        self.assertEqual(binary_search(self.PATHS, "missing.txt"), -1)

    def test_empty_list(self):
        self.assertEqual(linear_search([], "a.txt"), -1)
        self.assertEqual(binary_search([], "a.txt"), -1)

    def test_indexes_match(self):
        for target in self.PATHS + ["zzz"]:
            self.assertEqual(linear_search(self.PATHS, target),
                             binary_search(self.PATHS, target))


SIZES = [100, 10_000, 100_000]
TRIALS = 3


def time_sort(sort_function, source, expected):
    """Return the mean seconds over TRIALS timed calls."""
    times = []
    for _ in range(TRIALS):
        data = source.copy()
        start = perf_counter()
        result = sort_function(data)
        elapsed = perf_counter() - start
        assert result == expected, f"{sort_function.__name__} gave wrong order"
        times.append(elapsed)
    return sum(times) / len(times)


def run_timing():
    """Print ordered and shuffled timing tables (mean seconds)."""
    results = {"Ordered": {}, "Shuffled": {}}
    for n in SIZES:
        values = [f"file_{i:05d}.txt" for i in range(n)]
        shuffled = values.copy()
        random.Random(50300).shuffle(shuffled)
        inputs = {"Ordered": values, "Shuffled": shuffled}
        for label, source in inputs.items():
            for sort in SORTS:
                print(f"Timing {sort.__name__}, {label}, n={n}...", flush=True)
                results[label][(sort.__name__, n)] = time_sort(sort, source, values)

    for label in ("Ordered", "Shuffled"):
        print(f"\n{label} input")
        print("Sort".ljust(18) + "".join(f"n={n:,}".rjust(16) for n in SIZES))
        for sort in SORTS:
            row = sort.__name__.ljust(18)
            for n in SIZES:
                row += f"{results[label][(sort.__name__, n)]:.6f}".rjust(16)
            print(row)

if __name__ == "__main__":
    if "--timing" in sys.argv:
        run_timing()
    else:
        unittest.main()
    