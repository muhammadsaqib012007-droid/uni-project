# COM5013: University Library Catalogue and Loan Management System

- **Student Name:** Muhammad Saqib
- **Roll Number / Student ID:** 22430302
- **Module:** COM5013 Algorithms and Data Structures
- **Module Leader:** Dr Nicholas Day

## Overview
A University Library Catalogue and Loan Management System built in Python 3.11+ implementing custom data structures and algorithms from scratch:
1. **Custom Hash Table (`src/hash_table.py`)** – Separate chaining with dynamic resizing and >64-bit integer bit-mixing for $O(1)$ average ISBN lookups.
2. **Iterative Prefix Trie (`src/prefix_trie.py`)** – Character-indexed trie for case-insensitive title prefix autocomplete without recursion limits.
3. **Binary Min-Heap (`src/min_heap.py`)** – Array-backed priority queue for $O(1)$ earliest due-date inspection and $O(\log n)$ insertion/removal.
4. **Stable Merge Sort (`src/sorting.py`)** – Guaranteed $O(n \log n)$ sorting with custom key functions preserving relative order.

## Running the Project
```bash
# Run the interactive CLI & benchmark demo
python -m src.main

# Run the automated unit & 1,000,000-record scale tests
python -m unittest -v tests/test_library_system.py
```
