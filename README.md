# MSCS-532 Final Project: Binary Search Optimization

**Author:** Stephanie Peguero  
**Course:** MSCS-532: Algorithms and Data Structures  
**Institution:** University of the Cumberlands  

## Overview

This repository contains the Python prototype for the MSCS-532 final project. It compares three lookup methods on sorted lists of integer IDs: naive linear search, a pure-Python binary search loop, and Python's built-in `bisect` module.

## Files

* `search_algorithms.py` — Contains `linear_search`, `binary_search_python`, and `binary_search_bisect`.
* `test_searches.py` — Runs 9 checks to confirm all three functions return the same `True` or `False` results.
* `benchmark.py` — Times upfront sorting and lookup speed across four dataset sizes (1,000 to 150,000).

## Requirements

* Python 3 (uses only the standard library; no external packages required).

## How to Run

Run the unit tests first, then run the benchmark script from a terminal:

```bash
python3 test_searches.py
python3 benchmark.py
```