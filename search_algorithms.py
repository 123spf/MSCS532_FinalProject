
"""
search_algorithms.py

Contains three lookup functions that check whether a target molecule ID
exists in a sorted list of IDs:
1. linear_search: checks one item at a time in O(n) time.
2. binary_search_python: pure-Python binary search loop in O(log n) time.
3. binary_search_bisect: C-backed standard library binary search in O(log n) time.
"""

from bisect import bisect


def linear_search(sorted_ids, target_id):
    """
    Search for target_id by checking every item from start to finish.
    Returns True if found, or False if it is not in the list.
    """
    # Check each ID in the list one by one.
    for current_id in sorted_ids:
        # Stop immediately when a match is found.
        if current_id == target_id:
            return True

    # Return False if the loop finishes without finding a match.
    return False

def binary_search_python(sorted_ids, target_id):
    """
    Search a sorted list using a Python binary search loop.
    Returns True if found, or False if it is not in the list.
    """
    # Sets two boundary markers covering the entirety of the list.
    # Index 0 on the left. Last index on the right.
    left_boundary = 0
    right_boundary = len(sorted_ids) - 1

    # Continue searching until left_boundary and right_boundary meet or cross each other.
    while left_boundary <= right_boundary:
        # Calculate the middle index between left_boundary and right_boundary.
        mid = (left_boundary + right_boundary) // 2
        #Jumps directly to the middle id in O(1) time. Stores the value of the middle id in mid_value.
        mid_value = sorted_ids[mid]

        # Case 1: The middle item matches target_id.
        if mid_value == target_id:
            return True
        # Case 2: The middle item is less than the target.
        # The target is larger than left_boundary and mid_value, so discard the left smaller half, and move left_boundary, 1 index to the right of mid_value.
        elif mid_value < target_id:
            left_boundary = mid + 1
        # Case 3: The target is smaller, so discard the right larger half, and move right_boundary, 1 index to the left of mid_value.
        else:
            right_boundary = mid - 1

    # Return False if left_boundary moves past right_boundary (there are no more items to check). Item is not in the list.
    return False


def binary_search_bisect(sorted_ids, target_id):
    """
    Search a sorted list using Python's built-in bisect_left function.
    Returns True if found, or False if it is not in the list.
    """
    # Search for target_id in sorted list using bisect_left. 
    # Assign index the value of the first slot where target_id belongs in sorted_ids.
    index = bisect.bisect_left(sorted_ids, target_id)

    # Confirm two things before saying True:
    # 1. index is still inside the list (not past the last item).
    # 2. The value sitting at that index actually equals target_id.
    if index < len(sorted_ids) and sorted_ids[index] == target_id:
        return True

    # Otherwise, target_id was not in the list.
    return False