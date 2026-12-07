# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""CLI demo and benchmark runner for the University Library DSA system."""

import time
from datetime import datetime
from src.hash_table import HashTable
from src.library_system import LibraryCatalog
from src.models import BookItem


def seed_sample_books(catalog: LibraryCatalog) -> None:
    """Populates the catalogue with initial computer science textbooks."""
    samples = [
        BookItem(9780262046305, "Introduction to Algorithms", "Cormen et al.", 2022, 5, 5),
        BookItem(9781118290279, "Data Structures and Algorithms in Python", "Goodrich et al.", 2013, 3, 3),
        BookItem(9780321573513, "Algorithms", "Sedgewick & Wayne", 2011, 4, 4),
        BookItem(9783030542559, "The Algorithm Design Manual", "Steven Skiena", 2020, 2, 2),
        BookItem(9780134093413, "Introduction to Linear Algebra", "Gilbert Strang", 2016, 3, 3),
    ]
    for book in samples:
        catalog.add_book(book)


def run_benchmark() -> None:
    """Runs a quick 1,000,000-record insertion and lookup benchmark."""
    n = 1_000_000
    print(f"\nRunning 1,000,000-record HashTable benchmark...")
    ht: HashTable[int, int] = HashTable(initial_capacity=1_048_576)

    t0 = time.perf_counter()
    for i in range(n):
        ht.insert(9780000000000 + i, i)
    insert_time = time.perf_counter() - t0

    t1 = time.perf_counter()
    for i in range(0, n, 100):
        _ = ht.get(9780000000000 + i)
    lookup_time = time.perf_counter() - t1

    print(f"Inserted {n:,} items in {insert_time:.4f}s")
    print(f"Performed 10,000 sample lookups in {lookup_time:.4f}s")


def main() -> None:
    catalog = LibraryCatalog()
    seed_sample_books(catalog)

    print("============================================================")
    print("COM5013 University Library Catalogue & Loan Management System")
    print("Student: Muhammad Saqib | Roll Number: 22430302")
    print("============================================================")

    while True:
        print("\n1. Search by ISBN")
        print("2. Search by Title Prefix")
        print("3. Checkout Book")
        print("4. Return Book")
        print("5. View Earliest Due Loan")
        print("6. Display Sorted Catalogue (Merge Sort)")
        print("7. Run 1M-Record Scale Benchmark")
        print("0. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            isbn = int(input("Enter ISBN: ").strip())
            book = catalog.find_by_isbn(isbn)
            print(book if book else "Book not found.")
        elif choice == "2":
            prefix = input("Enter title prefix: ").strip()
            matches = catalog.search_by_title_prefix(prefix)
            for b in matches:
                print(f"- {b.title} (ISBN: {b.isbn}, Available: {b.available_copies}/{b.total_copies})")
            if not matches:
                print("No matching books found.")
        elif choice == "3":
            isbn = int(input("Enter ISBN to checkout: ").strip())
            student_id = input("Enter Student ID: ").strip()
            days = int(input("Loan duration in days (default 14): ").strip() or "14")
            try:
                loan = catalog.checkout_book(isbn, student_id, loan_days=days)
                due_str = datetime.fromtimestamp(loan.due_timestamp).strftime("%Y-%m-%d %H:%M")
                print(f"Loan created! Loan ID: {loan.loan_id} | Due: {due_str}")
            except Exception as exc:
                print(f"Error: {exc}")
        elif choice == "4":
            loan_id = input("Enter Loan ID to return: ").strip()
            if catalog.return_book(loan_id):
                print("Book returned successfully.")
            else:
                print("Invalid or already returned Loan ID.")
        elif choice == "5":
            loan = catalog.get_next_due_loan()
            if loan:
                due_str = datetime.fromtimestamp(loan.due_timestamp).strftime("%Y-%m-%d %H:%M")
                print(f"Earliest Due Loan -> ID: {loan.loan_id}, ISBN: {loan.isbn}, Student: {loan.student_id}, Due: {due_str}")
            else:
                print("No active loans.")
        elif choice == "6":
            sort_by = input("Sort by (title / year / author): ").strip().lower() or "title"
            for b in catalog.get_sorted_catalogue(sort_by=sort_by):
                print(f"[{b.publication_year}] {b.title} by {b.author} (ISBN: {b.isbn})")
        elif choice == "7":
            run_benchmark()
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
