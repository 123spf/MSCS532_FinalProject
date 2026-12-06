"""
search_algorithms.py

Holds three lookup functions that check if a target molecule ID is in a
sorted list of IDs:
1. linear_search: checks items one by one in O(n) time.
2. binary_search_python: pure-Python binary search loop in O(log n) time.
3. binary_search_bisect: C-backed standard library binary search in O(log n) time.
"""

import bisect


def linear_search(sorted_ids, target_id):
    """
    Search for target_id from start to finish.
    Returns True if found, or False if it is not in the list.
    """
    # Check each ID one by one (no early exit on misses so this stays a naive baseline).
    for current_id in sorted_ids:
        # Stop and return True as soon as match is found.
        if current_id == target_id:
            return True

    # If no match, the target is not there.
    return False


def binary_search_python(sorted_ids, target_id):
    """
    Search a sorted list with an iterative Python binary search.
    Returns True if found, or False if it is not in the list.
    """
    # Set two index markers to cover the whole list (start and end).
    left_boundary = 0
    right_boundary = len(sorted_ids) - 1

    # Keep cutting the search range in half until the markers cross.
    while left_boundary <= right_boundary:
        # Find the middle index and grab its value.
        mid = (left_boundary + right_boundary) // 2
        mid_value = sorted_ids[mid]

        # Case 1: The middle value matches the target.
        if mid_value == target_id:
            return True
        # Case 2: Target is larger, so skip the left half and move left_boundary right of mid.
        elif mid_value < target_id:
            left_boundary = mid + 1
        # Case 3: Target is smaller, so skip the right half and move right_boundary left of mid.
        else:
            right_boundary = mid - 1

    # The markers crossed without a match, so the target is missing.
    return False


def binary_search_bisect(sorted_ids, target_id):
    """
    Search a sorted list using Python's built-in bisect_left().
    Returns True if found, or False if it is not in the list.
    """
    # Find the first index where target_id would fit in sorted order (runs in compiled C).
    index = bisect.bisect_left(sorted_ids, target_id)

    # Check bounds first to avoid an IndexError if target_id is larger than every item,
    # then confirm the value at that index actually matches target_id.
    if index < len(sorted_ids) and sorted_ids[index] == target_id:
        return True

    # Otherwise, target_id is not in the list.
    return False
