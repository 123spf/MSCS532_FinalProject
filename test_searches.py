"""
test_searches.py

Tests linear_search, binary_search_python, and binary_search_bisect before
benchmarking to confirm all three return the same True or False answer.
"""

from search_algorithms import (
    binary_search_bisect,
    binary_search_python,
    linear_search,
)


def run_tests():
    """
    Run 9 standard and edge-case checks across all three search functions.
    """
    # Reusable sorted list for standard and out-of-range test cases.
    sample_ids = [10, 20, 30, 40, 50]

    # Each tuple is: (test name, sorted list, target ID, expected result).
    # Covers empty/single lists, endpoints, middle, and missing values (including above max).
    test_cases = [
        ("Empty list", [], 10, False),
        ("Single item found", [42], 42, True),
        ("Single item missing", [42], 99, False),
        ("First item", sample_ids, 10, True),
        ("Middle item", sample_ids, 30, True),
        ("Last item", sample_ids, 50, True),
        ("Missing smaller than minimum", sample_ids, 5, False),
        ("Missing between values", sample_ids, 25, False),
        ("Missing larger than maximum", sample_ids, 99, False),
    ]

    # Run every test case through all three search functions.
    for name, sorted_ids, target_id, expected in test_cases:
        linear_result = linear_search(sorted_ids, target_id)
        python_result = binary_search_python(sorted_ids, target_id)
        bisect_result = binary_search_bisect(sorted_ids, target_id)

        # Stop immediately with a clear message if any function disagrees.
        assert linear_result == expected, f"linear_search failed on: {name}"
        assert python_result == expected, f"binary_search_python failed on: {name}"
        assert bisect_result == expected, f"binary_search_bisect failed on: {name}"

        print(f"PASS: {name}")

    print("\nAll 9 tests passed for all three search functions.")


if __name__ == "__main__":
    run_tests()
