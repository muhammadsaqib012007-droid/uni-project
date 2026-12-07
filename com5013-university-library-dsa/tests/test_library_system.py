# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Unit and 1,000,000-item scale tests for the Library DSA project."""

import time
import unittest

from src.hash_table import HashTable
from src.library_system import LibraryCatalog
from src.models import BookItem
from src.sorting import merge_sort


class TestLibrarySystem(unittest.TestCase):
    """Tests normal behaviour, edge cases, >64-bit keys, and 1M scale."""

    def test_01_empty_structures(self) -> None:
        """Check that querying an empty library returns None/empty lists without crashing."""
        catalog = LibraryCatalog()
        self.assertEqual(catalog.total_unique_titles, 0)
        self.assertIsNone(catalog.find_by_isbn(9780262046305))
        self.assertEqual(catalog.search_by_title_prefix("Algorithms"), [])
        self.assertIsNone(catalog.get_next_due_loan())
        self.assertEqual(catalog.get_sorted_catalogue(), [])
        self.assertFalse(catalog.return_book("NONEXISTENT"))

    def test_02_zero_and_null_values(self) -> None:
        """Check zero values (ISBN 0, 0 copies) and None/empty inputs."""
        ht: HashTable[int, str] = HashTable()
        ht.insert(0, "Zero-Key-Record")
        self.assertEqual(ht.get(0), "Zero-Key-Record")
        self.assertIsNone(ht.get(None))  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            ht.insert(None, "Invalid")  # type: ignore[arg-type]

        catalog = LibraryCatalog()
        zero_book = BookItem(
            isbn=0,
            title="Zero Epoch Archive",
            author="System",
            publication_year=0,
            total_copies=0,
            available_copies=0,
        )
        catalog.add_book(zero_book)
        self.assertEqual(catalog.find_by_isbn(0).title, "Zero Epoch Archive")
        self.assertEqual(catalog.search_by_title_prefix(""), [])
        with self.assertRaises(RuntimeError):
            catalog.checkout_book(0, "STU1001")

    def test_03_large_integers_over_64_bits(self) -> None:
        """Check keys larger than 64-bit unsigned max (2^64 - 1)."""
        catalog = LibraryCatalog()
        huge_isbn_1 = (1 << 80) + 9780134093413   # 81-bit number
        huge_isbn_2 = (1 << 128) + 9781491957660  # 129-bit number
        catalog.add_book(BookItem(isbn=huge_isbn_1, title="Quantum Algorithms", author="Nielsen", publication_year=2024))
        catalog.add_book(BookItem(isbn=huge_isbn_2, title="Distributed Systems", author="Kleppmann", publication_year=2023))

        self.assertEqual(catalog.find_by_isbn(huge_isbn_1).title, "Quantum Algorithms")
        self.assertEqual(catalog.find_by_isbn(huge_isbn_2).title, "Distributed Systems")
        self.assertEqual(len(catalog.search_by_title_prefix("Quantum")), 1)

    def test_04_loan_workflow_and_min_heap_ordering(self) -> None:
        """Check that MinHeap always returns the earliest due loan, even after returns."""
        catalog = LibraryCatalog()
        catalog.add_book(
            BookItem(
                isbn=9780262046305,
                title="Introduction to Algorithms",
                author="Cormen",
                publication_year=2022,
                total_copies=3,
                available_copies=3,
            )
        )
        loan_14d = catalog.checkout_book(9780262046305, "STU01", loan_days=14)
        loan_2d = catalog.checkout_book(9780262046305, "STU02", loan_days=2)
        loan_7d = catalog.checkout_book(9780262046305, "STU03", loan_days=7)

        self.assertEqual(catalog.find_by_isbn(9780262046305).available_copies, 0)
        self.assertEqual(catalog.get_next_due_loan().loan_id, loan_2d.loan_id)

        # Returning the 2-day loan should make the 7-day loan show up next
        self.assertTrue(catalog.return_book(loan_2d.loan_id))
        self.assertEqual(catalog.get_next_due_loan().loan_id, loan_7d.loan_id)
        self.assertEqual(catalog.find_by_isbn(9780262046305).available_copies, 1)

    def test_05_merge_sort_stability(self) -> None:
        """Check that Merge Sort keeps original order when sort keys match."""
        books = [
            BookItem(isbn=1, title="Alpha", author="Author A", publication_year=2020),
            BookItem(isbn=2, title="Beta", author="Author B", publication_year=2020),
            BookItem(isbn=3, title="Gamma", author="Author C", publication_year=2019),
        ]
        sorted_books = merge_sort(books, key_func=lambda b: b.publication_year)
        self.assertEqual([b.isbn for b in sorted_books], [3, 1, 2])

    def test_06_scalability_one_million_records(self) -> None:
        """Benchmark HashTable insertion and lookup across 1,000,000 items."""
        n = 1_000_000
        ht: HashTable[int, int] = HashTable(initial_capacity=1_048_576)

        t0 = time.perf_counter()
        for i in range(n):
            ht.insert(9780000000000 + i, i)
        insert_elapsed = time.perf_counter() - t0

        t1 = time.perf_counter()
        for i in range(0, n, 100):
            val = ht.get(9780000000000 + i)
            self.assertEqual(val, i)
        lookup_elapsed = time.perf_counter() - t1

        self.assertEqual(len(ht), n)
        self.assertLess(insert_elapsed, 6.0)
        self.assertLess(lookup_elapsed, 0.25)


if __name__ == "__main__":
    unittest.main(verbosity=2)
