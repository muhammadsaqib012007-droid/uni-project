# Architecture & Empirical Benchmarks
**Student Name:** Muhammad Saqib | **Roll Number / Student ID:** 22430302

## Architectural Summary
- **ISBN Exact Lookup:** Custom `HashTable` using separate chaining (`LOAD_FACTOR_THRESHOLD = 0.75`) and 64-bit+ integer mixing.
- **Prefix Autocomplete:** Iterative `PrefixTrie` using an explicit stack to prevent `RecursionError` on deep strings.
- **Due-Date Priority Queue:** `MinHeap` storing `LoanRecord` instances ordered by `due_timestamp`, paired with lazy deletion upon book return.
- **Catalogue Reporting:** Stable recursive `merge_sort` supporting sorting by `title`, `year`, or `author`.

## Complexity Summary
| Operation | Data Structure / Algorithm | Best | Average | Worst | Aux Space |
| :--- | :--- | :---: | :---: | :---: | :---: |
| ISBN Lookup | Custom Hash Table (Chaining) | $O(1)$ | $O(1)$ | $O(n)$ | $O(n)$ |
| Title Prefix Search | Iterative Prefix Trie | $O(L)$ | $O(L + k)$ | $O(L + k)$ | $O(N \cdot \Sigma)$ |
| Earliest Due Loan | Binary Min-Heap | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(n)$ |
| Catalogue Sort | Stable Merge Sort | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ |
