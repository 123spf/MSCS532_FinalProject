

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


