# ==============================================================================
# Module: COM5013 Algorithms and Data Structures
# Student Name: Muhammad Saqib
# Roll Number / Student ID: 22430302
# ==============================================================================
"""Custom Hash Table built with separate chaining and dynamic resizing."""

from typing import Any, Generic, Iterator, List, Optional, Tuple, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class _ChainNode(Generic[K, V]):
    """Linked list node for handling collisions inside a bucket."""
    __slots__ = ("key", "value", "next")

    def __init__(self, key: K, value: V, next_node: Optional["_ChainNode[K, V]"] = None) -> None:
        self.key: K = key
        self.value: V = value
        self.next: Optional["_ChainNode[K, V]"] = next_node


class HashTable(Generic[K, V]):
    """Hash table supporting >64-bit integer keys and string keys."""
    LOAD_FACTOR_THRESHOLD: float = 0.75

    def __init__(self, initial_capacity: int = 16) -> None:
        if initial_capacity < 4:
            initial_capacity = 4
        self._capacity: int = initial_capacity
        self._size: int = 0
        self._buckets: List[Optional[_ChainNode[K, V]]] = [None] * self._capacity

    def __len__(self) -> int:
        return self._size

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def load_factor(self) -> float:
        return self._size / self._capacity

    def _hash(self, key: K) -> int:
        """Hashes integers (including >64-bit numbers) and strings into bucket indices."""
        if isinstance(key, int):
            # Bit-mixing helps spread large >64-bit integers evenly across buckets
            mixed = key ^ (key >> 33)
            mixed = (mixed * 0xFF51AFD7ED558CCD) ^ (mixed >> 33)
            return mixed % self._capacity

        key_str = str(key)
        hash_val = 0
        prime = 31
        for char in key_str:
            hash_val = (hash_val * prime + ord(char)) % self._capacity
        return hash_val

    def _resize(self, new_capacity: int) -> None:
        """Doubles bucket capacity and re-inserts existing entries."""
        old_buckets = self._buckets
        self._capacity = new_capacity
        self._buckets = [None] * self._capacity
        self._size = 0
        for head in old_buckets:
            current = head
            while current is not None:
                self.insert(current.key, current.value)
                current = current.next

    def insert(self, key: K, value: V) -> None:
        """Inserts or updates a key-value pair in amortised O(1) time."""
        if key is None:
            raise ValueError("HashTable keys cannot be None.")
        if (self._size + 1) / self._capacity > self.LOAD_FACTOR_THRESHOLD:
            self._resize(self._capacity * 2)

        index = self._hash(key)
        current = self._buckets[index]
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next

        self._buckets[index] = _ChainNode(key, value, self._buckets[index])
        self._size += 1

    def get(self, key: K, default: Any = None) -> Optional[V]:
        """Looks up a key and returns its value in O(1) average time."""
        if key is None:
            return default
        index = self._hash(key)
        current = self._buckets[index]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return default

    def remove(self, key: K) -> bool:
        """Removes a key if found and returns True."""
        if key is None:
            return False
        index = self._hash(key)
        current = self._buckets[index]
        prev: Optional[_ChainNode[K, V]] = None
        while current is not None:
            if current.key == key:
                if prev is None:
                    self._buckets[index] = current.next
                else:
                    prev.next = current.next
                self._size -= 1
                return True
            prev = current
            current = current.next
        return False

    def items(self) -> Iterator[Tuple[K, V]]:
        """Iterates through all stored (key, value) pairs."""
        for head in self._buckets:
            current = head
            while current is not None:
                yield (current.key, current.value)
                current = current.next
