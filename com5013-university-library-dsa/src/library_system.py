# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Main LibraryCatalog class connecting HashTable, PrefixTrie, MinHeap, and Merge Sort."""

from datetime import datetime, timedelta
from typing import List, Optional
import uuid

from src.hash_table import HashTable
from src.min_heap import MinHeap
from src.models import BookItem, LoanRecord
from src.prefix_trie import PrefixTrie
from src.sorting import merge_sort


class LibraryCatalog:
    """Handles book inventory, prefix search, loans, and sorted reports."""

    def __init__(self, initial_capacity: int = 32) -> None:
        self._books: HashTable[int, BookItem] = HashTable(initial_capacity=initial_capacity)
        self._title_trie: PrefixTrie = PrefixTrie()
        self._active_loans: HashTable[str, LoanRecord] = HashTable(initial_capacity=32)
        self._due_heap: MinHeap[LoanRecord] = MinHeap()

    @property
    def total_unique_titles(self) -> int:
        return len(self._books)

    def add_book(self, book: BookItem) -> None:
        """Adds a new book or increases copy counts if the ISBN already exists."""
        existing = self._books.get(book.isbn)
        if existing is not None:
            existing.total_copies += book.total_copies
            existing.available_copies += book.available_copies
            return
        self._books.insert(book.isbn, book)
        self._title_trie.insert(book.title, book.isbn)

    def find_by_isbn(self, isbn: int) -> Optional[BookItem]:
        """Finds a book by ISBN in O(1) average time."""
        return self._books.get(isbn)

    def search_by_title_prefix(self, prefix: str, limit: int = 20) -> List[BookItem]:
        """Searches books by title prefix in O(L + k) time."""
        isbns = self._title_trie.search_prefix(prefix, limit=limit)
        results: List[BookItem] = []
        for isbn in isbns:
            book = self._books.get(isbn)
            if book is not None:
                results.append(book)
        return results

    def remove_book(self, isbn: int) -> bool:
        """Deletes a book from both the hash table and prefix trie."""
        book = self._books.get(isbn)
        if book is None:
            return False
        self._title_trie.remove(book.title, isbn)
        return self._books.remove(isbn)

    def checkout_book(self, isbn: int, student_id: str, loan_days: int = 14) -> LoanRecord:
        """Creates a loan if copies are free and adds it to the due-date MinHeap."""
        if not student_id or not student_id.strip():
            raise ValueError("Valid student_id is required.")
        book = self._books.get(isbn)
        if book is None:
            raise KeyError(f"Book with ISBN {isbn} not found.")
        if book.available_copies <= 0:
            raise RuntimeError(f"No available copies for '{book.title}'.")

        book.available_copies -= 1
        now = datetime.now()
        due_dt = now + timedelta(days=loan_days)
        loan = LoanRecord(
            due_timestamp=due_dt.timestamp(),
            loan_id=str(uuid.uuid4())[:8],
            isbn=isbn,
            student_id=student_id.strip(),
            borrowed_at=now.timestamp(),
        )
        self._active_loans.insert(loan.loan_id, loan)
        self._due_heap.push(loan)
        return loan

    def return_book(self, loan_id: str) -> bool:
        """Marks a loan as returned and adds the copy back to stock."""
        loan = self._active_loans.get(loan_id)
        if loan is None or loan.returned:
            return False
        loan.returned = True
        self._active_loans.remove(loan_id)
        book = self._books.get(loan.isbn)
        if book is not None and book.available_copies < book.total_copies:
            book.available_copies += 1
        return True

    def get_next_due_loan(self) -> Optional[LoanRecord]:
        """Returns the earliest active due loan, skipping already-returned ones."""
        while not self._due_heap.is_empty():
            top = self._due_heap.peek()
            if top is not None and top.returned:
                self._due_heap.pop_min()
            else:
                return top
        return None

    def get_sorted_catalogue(self, sort_by: str = "title") -> List[BookItem]:
        """Returns a sorted list of all books using Merge Sort."""
        all_books = [book for _, book in self._books.items()]
        if sort_by == "year":
            return merge_sort(all_books, key_func=lambda b: b.publication_year)
        if sort_by == "author":
            return merge_sort(all_books, key_func=lambda b: b.author.lower())
        return merge_sort(all_books, key_func=lambda b: b.title.lower())
