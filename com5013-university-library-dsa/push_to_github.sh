#!/usr/bin/env bash
# ==============================================================================
# GitHub Setup & Commit Script
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================

git init
git checkout -b main
git config user.name "Muhammad Saqib (22430302)"
git config user.email "22430302@bucks.ac.uk"

git add src/models.py README.md
git commit -m "feat(models): add BookItem and LoanRecord dataclasses (#1) - Muhammad Saqib (22430302)"

git add src/hash_table.py
git commit -m "feat(hash-table): implement separate chaining hash table with resizing (#2)"

git add src/prefix_trie.py
git commit -m "feat(trie): add iterative PrefixTrie for title search (#3)"

git add src/min_heap.py src/sorting.py
git commit -m "feat(algorithms): add Binary MinHeap and stable Merge Sort (#4)"

git add src/library_system.py
git commit -m "fix(loans): skip returned loans lazily in MinHeap peek (#5)"

git add tests/test_library_system.py docs/wiki_architecture_and_benchmarks.md
git commit -m "test(suite): add edge cases, >64-bit keys, and 1M scale tests (#6)"

git add src/__init__.py src/main.py tests/__init__.py push_to_github.sh
git commit -m "chore(cli): add interactive CLI runner and package init files"

# Replace <your-username> with your GitHub username before pushing:
# git remote add origin https://github.com/<your-username>/com5013-university-library-dsa.git
# git push -u origin main
