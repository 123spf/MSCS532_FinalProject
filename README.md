# Binary Search Optimization

## Project Overview

Binary Search Optimization is a Python benchmarking project that compares three lookup methods on large sorted lists of integer IDs: naive linear search, a pure-Python iterative binary search loop, and Python's C-backed `bisect` module. The project evaluates how both algorithmic complexity O(n) versus O(log n) and CPython interpreter overhead affect search performance, while also measuring the upfront sorting cost required before binary search can run.

## Project Status

Academic benchmarking project completed for **MSCS-532: Algorithms and Data Structures** at the University of the Cumberlands. All search implementations, automated edge-case tests, and benchmark scripts are implemented and runnable locally from the command line.

## Technologies Used

* **Language:** Python 3
* **Dependencies:** Python standard library only (`bisect`, `time`, and built-in modules; no external packages required)

## Key Features

* **Three Lookup Implementations:** Implements `linear_search`, `binary_search_python`, and `binary_search_bisect` behind a consistent boolean lookup interface.
* **Automated Equivalence & Edge-Case Testing:** Verifies through 9 assertions that all three functions return identical `True` or `False` results across standard and boundary cases.
* **Multi-Scale Performance Benchmarking:** Measures upfront sorting cost and repeated lookup runtimes across four dataset sizes (`1,000`, `10,000`, `50,000`, and `150,000` sorted integer IDs).

## Technical Decisions

* **Iterative Pure-Python Binary Search (`binary_search_python`):** Implemented iteratively rather than recursively to run in O(log n) time and O(1) auxiliary space without call-stack overhead.
* **C-Backed `bisect.bisect_left()` with Bounds Checking (`binary_search_bisect`):** Used Python's compiled `bisect` module to reduce CPython loop overhead while guarding index bounds so out-of-range targets return `False` safely.
* **High-Resolution Repeated Timing (`time.perf_counter()`):** Timed 1,000 queries per trial across 5 trials at each dataset size to reduce timing noise, and timed upfront sorting separately so the break-even trade-off between sorting and repeated lookups remains clear.

## Repository Structure

* `search_algorithms.py`: Implements `linear_search`, `binary_search_python`, and `binary_search_bisect`.
* `test_searches.py`: Runs 9 automated checks confirming identical `True` or `False` results across empty lists, single-element lists, boundary endpoints, and out-of-range misses.
* `benchmark.py`: Benchmarks upfront sorting and lookup speed across four dataset sizes (`1,000` to `150,000`).

## Testing and Results

* **Automated Validation:** All **9 test cases** in `test_searches.py` pass across all three search implementations.
* **Peak Scaling Result:** At `n = 150,000` sorted records, `binary_search_bisect` achieved up to a **4,317.4x speedup** over `linear_search`, demonstrating both the scaling benefit of O(log n) search and the practical speed gain of compiled standard-library code over a pure-Python loop.
* Run `python3 benchmark.py` locally to generate the full timing breakdown (including upfront sorting time) on your machine across all four dataset sizes.

## Installation and Usage

No external packages or virtual environment setup are required. Ensure **Python 3** is installed, then clone the repository and run the tests before the benchmarks:

```bash
git clone https://github.com/123spf/MSCS532_FinalProject.git
cd MSCS532_FinalProject

# Run the 9 automated correctness and edge-case checks
python3 test_searches.py

# Run sorting and lookup benchmarks across 1,000 to 150,000 elements
python3 benchmark.py
```

## Limitations and Future Improvements

### Current Limitations

* **Sorted Input Prerequisite:** Binary search requires pre-sorted data, so the upfront O(n *log n) sort cost only pays off when a dataset is queried repeatedly rather than searched once.
* **Synthetic In-Memory Datasets:** Benchmarks operate on generated integer ID lists in memory rather than external files or database records.
* **Hardware-Dependent Timings:** Raw millisecond measurements vary across CPU speeds, Python versions, and background system load.

### Planned Improvements

* Add hash-based lookup comparisons (`set` or `dict`) to evaluate memory-versus-speed trade-offs against sorted lists.
* Add command-line arguments to customize dataset sizes, trial counts, and optional CSV result export.
* Configure GitHub Actions to run `test_searches.py` automatically on every push.
