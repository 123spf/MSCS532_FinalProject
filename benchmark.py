"""
benchmark.py

Times linear_search, binary_search_python, and binary_search_bisect across
four sorted list sizes using one warm-up pass, five timed trials, and
time.perf_counter().
"""

import random
import statistics
import time

from search_algorithms import (
    binary_search_bisect,
    binary_search_python,
    linear_search,
)


def build_queries(sorted_ids, num_queries):
    """
    Build a mixed query batch: half existing IDs (hits) and half missing IDs
    (misses) to test both successful and unsuccessful lookups.
    """
    half = num_queries // 2

    # Pick random existing IDs from sorted_ids for the hits.
    hits = random.choices(sorted_ids, k=half)

    # Since sorted_ids only holds even numbers (0, 2, 4, ...),
    # generating odd numbers guarantees misses without extra checks.
    misses = [
        random.randint(0, len(sorted_ids) - 1) * 2 + 1
        for _ in range(num_queries - half)
    ]

    # Combine hits and misses, then shuffle so they are mixed together.
    queries = hits + misses
    random.shuffle(queries)
    return queries


def time_search(search_func, sorted_ids, queries, num_trials):
    """
    Run one untimed warm-up pass, then time num_trials full passes over
    queries. Returns the trial times in milliseconds.
    """
    # Run one warm-up pass first so Python and memory settle before timing.
    for target_id in queries:
        search_func(sorted_ids, target_id)

    # Time each full pass using perf_counter() for high-resolution timing.
    
    trial_times_ms = []
    for _ in range(num_trials):
        start = time.perf_counter()
        for target_id in queries:
            search_func(sorted_ids, target_id)
        end = time.perf_counter()

        # Convert seconds to milliseconds so small times are easier to compare.
        elapsed_ms = (end - start) * 1000
        trial_times_ms.append(elapsed_ms)

    return trial_times_ms


def run_benchmarks():
    """
    Build four dataset sizes, time upfront sorting separately, benchmark all
    three search functions, and print a summary for each size.
    """
    # Fix the random seed so every run uses the exact same data and queries.
    random.seed(42)

    # Test four non-power-of-two sizes up to 150,000.
    sizes = [1000, 10000, 50000, 150000]
    num_queries = 1000
    num_trials = 5

    print(f"Benchmark settings: {num_queries} queries per trial, {num_trials} trials\n")

    for size in sizes:
        print(f"Running size n = {size:,}...")

        # Make even-numbered IDs and shuffle them to simulate unsorted input.
        unsorted_ids = [i * 2 for i in range(size)]
        random.shuffle(unsorted_ids)

        # Time the one-time sort separately to measure the upfront sort cost.
        sort_start = time.perf_counter()
        sorted_ids = sorted(unsorted_ids)
        sort_ms = (time.perf_counter() - sort_start) * 1000

        # Build the 1,000 mixed queries before starting the search timers.
        queries = build_queries(sorted_ids, num_queries)

        # Time all three search functions on the exact same list and queries.
        linear_times = time_search(linear_search, sorted_ids, queries, num_trials)
        python_times = time_search(binary_search_python, sorted_ids, queries, num_trials)
        bisect_times = time_search(binary_search_bisect, sorted_ids, queries, num_trials)

        # Find median and mean for each method.
        lin_med = statistics.median(linear_times)
        lin_mean = statistics.mean(linear_times)

        py_med = statistics.median(python_times)
        py_mean = statistics.mean(python_times)

        bis_med = statistics.median(bisect_times)
        bis_mean = statistics.mean(bisect_times)

        # Calculate speedup ratios from the median times.
        python_speedup = lin_med / py_med
        bisect_speedup = lin_med / bis_med
        bisect_vs_python = py_med / bis_med

        # Print the summary metrics for this dataset size.
        print(f"  One-time sort cost: {sort_ms:.3f} ms")
        print(f"  Linear Search:        median = {lin_med:.3f} ms | mean = {lin_mean:.3f} ms")
        print(f"  Pure-Python Binary:   median = {py_med:.3f} ms | mean = {py_mean:.3f} ms")
        print(f"  Built-in bisect:      median = {bis_med:.3f} ms | mean = {bis_mean:.3f} ms")
        print(f"  Speedup (Linear / Pure-Python): {python_speedup:.1f}x")
        print(f"  Speedup (Linear / bisect):      {bisect_speedup:.1f}x")
        print(f"  Speedup (Pure-Python / bisect): {bisect_vs_python:.2f}x\n")


if __name__ == "__main__":
    run_benchmarks()
