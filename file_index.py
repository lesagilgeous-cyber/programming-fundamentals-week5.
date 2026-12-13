import os


def collect_files(root):
    """Return relative file paths and warnings."""
    if not os.path.isdir(root):
        raise ValueError(f"Not a valid directory: {root}")

    paths = []
    warnings = []

    def visit(folder):
        try:
            with os.scandir(folder) as it:
                entries = list(it)
        except OSError as error:
            warnings.append(f"Cannot access {folder}: {error}")
            return

        for entry in entries:
            try:
                if entry.is_dir(follow_symlinks=False):
                    visit(entry.path)
                elif entry.is_file(follow_symlinks=False):
                    relative = os.path.relpath(entry.path, root)
                    paths.append(relative.replace(os.sep, "/"))
            except OSError as error:
                warnings.append(f"Cannot access {entry.path}: {error}")

    visit(root)
    return paths, warnings


def bubble_sort(items):
    """Return a new sorted list; stop early if a pass makes no swap."""
    result = items.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(items):
    """Return a new sorted list by repeatedly selecting the smallest item."""
    result = items.copy()
    for i in range(len(result)):
        smallest = i
        for j in range(i + 1, len(result)):
            if result[j] < result[smallest]:
                smallest = j
        result[i], result[smallest] = result[smallest], result[i]
    return result


def insertion_sort(items): 
    """Return a new sorted list by inserting each item into the sorted prefix."""   
    result = items.copy()
    for i in range(1, len(result)):
        value = result[i]
        j = i - 1
        while j >= 0 and result[j] > value:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = value
    return result


def merge_sort(items):
    """Return a new sorted list by splitting in halves and merging them."""
    if len(items) <= 1:
        return items.copy()

    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    return merged + left[i:] + right[j:]


def quick_sort(items):
    """Return a new sorted list; the pivot is the middle element."""
    if len(items) <= 1:
        return items.copy()

    pivot = items[len(items) // 2]
    lower = [item for item in items if item < pivot]
    equal = [item for item in items if item == pivot]
    higher = [item for item in items if item > pivot]
    return quick_sort(lower) + equal + quick_sort(higher)


def linear_search(items, target):
    """Return the first index of target, or -1 if it is absent."""
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binary_search(items, target, low=0, high=None):
    """Return the index of target in a sorted list, or -1, using recursive bounds."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1

    middle = (low + high) // 2
    if items[middle] == target:
        return middle
    if target < items[middle]:
        return binary_search(items, target, low, middle - 1)
    return binary_search(items, target, middle + 1, high)


def main():
    """Run the interactive file index application."""
    root = input("Starting directory: ").strip()

    try:
        paths, warnings = collect_files(root)
    except ValueError as error:
        print(f"Error: {error}")
        return

    expected = merge_sort(paths)
    sort_results = {
        "bubble sort": bubble_sort(paths),
        "selection sort": selection_sort(paths),
        "insertion sort": insertion_sort(paths),
        "merge sort": merge_sort(paths),
        "quick sort": quick_sort(paths),
    }

    for name, result in sort_results.items():
        if result != expected:
            raise AssertionError(f"{name} did not produce the expected order")

    print(f"\nFiles found: {len(expected)}")
    print("Paths (merge-sort order):")
    for path in expected:
        print(path)

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"- {warning}")

    target = input("Relative path to find: ").strip()
    print(f"Linear search index: {linear_search(expected, target)}")
    print(f"Binary search index: {binary_search(expected, target)}")

if __name__ == "__main__":
    main()
